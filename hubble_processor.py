import os
import io
import base64
import json
import tempfile
import numpy as np
from pathlib import Path
from astropy.io import fits
from astropy.visualization import (ZScaleInterval, AsinhStretch, ImageNormalize)
import matplotlib.pyplot as plt
from astroquery.mast import Observations
from config import (PREFERRED_FILTERS, DRIZZLED_TAGS, SUPPORTED_INSTRUMENTS,
                   DOWNLOAD_DIR, DEFAULT_TARGET)
from smart_hubble_selector import SmartHubbleSelector


class HubbleProcessor:
    """Classe para processar dados do Hubble Space Telescope"""

    def __init__(self, download_dir=DOWNLOAD_DIR):
        self.download_dir = Path(download_dir)
        self.download_dir.mkdir(exist_ok=True)
        self.selector = SmartHubbleSelector()
        self.use_smart_selection = True  # Ativar seleção inteligente por padrão
        self.auto_16_9 = True  # Conversão 16:9 ativa por padrão

    def search_hst_products(self, target=DEFAULT_TARGET, radius="0.02 deg"):
        """
        Busca produtos do Hubble no MAST/HLA

        Args:
            target: Nome do alvo ou coordenadas
            radius: Raio de busca em graus

        Returns:
            Tabela de produtos filtrados
        """
        try:
            # Busca observações do Hubble
            obs = Observations.query_object(target, radius=radius)
            obs = obs[obs["obs_collection"] == "HST"]

            # Filtra instrumentos suportados
            obs = obs[np.isin(obs["instrument_name"], SUPPORTED_INSTRUMENTS)]

            if len(obs) == 0:
                raise ValueError(f"Nenhuma observação encontrada para {target}")

            # Obtém lista de produtos
            products = Observations.get_product_list(obs)

            # Prioriza produtos drizzled
            mask = np.zeros(len(products), dtype=bool)

            if "productSubGroupDescription" in products.colnames:
                mask |= np.isin(products["productSubGroupDescription"],
                              DRIZZLED_TAGS["productSubGroupDescription"])

            if "productType" in products.colnames:
                mask &= np.isin(products["productType"], DRIZZLED_TAGS["productType"])

            drizzled = products[mask]

            # Se não há drizzled, usa qualquer produto SCIENCE
            if len(drizzled) == 0:
                drizzled = products[products["productType"] == "SCIENCE"]

            return drizzled

        except Exception as e:
            raise RuntimeError(f"Erro na busca de produtos: {str(e)}")

    def pick_best_by_filters(self, products, wishlist):
        """
        Escolhe o melhor produto para cada filtro desejado

        Args:
            products: Tabela de produtos
            wishlist: Lista de filtros preferenciais

        Returns:
            Melhor produto encontrado ou None
        """
        for filt in wishlist:
            # Filtra produtos que contenham o filtro
            if "filters" in products.colnames:
                hits = products[[filt in (str(products[i]["filters"]) or "") for i in range(len(products))]]
            else:
                continue

            if len(hits) > 0:
                # Prefere arquivos .fits
                fits_hits = hits[[str(hits[i]["productFilename"]).lower().endswith(".fits")
                                for i in range(len(hits))]]

                if len(fits_hits) > 0:
                    return fits_hits[0]

        return None

    def download_product(self, row, dest_dir):
        """
        Baixa um produto específico

        Args:
            row: Linha da tabela de produtos
            dest_dir: Diretório de destino

        Returns:
            Caminho do arquivo baixado
        """
        try:
            manifest = Observations.download_products(
                row,
                mrp_only=False,
                download_dir=str(dest_dir)
            )

            if len(manifest) == 0:
                raise RuntimeError("Download falhou - nenhum arquivo baixado")

            path = Path(manifest["Local Path"][0])
            return path

        except Exception as e:
            raise RuntimeError(f"Erro no download: {str(e)}")

    def load_primary_image_hdu(self, fits_path):
        """
        Carrega a imagem primária de um arquivo FITS

        Args:
            fits_path: Caminho do arquivo FITS

        Returns:
            Array numpy com a imagem
        """
        try:
            with fits.open(fits_path) as hdul:
                # Procura por HDU com dados 2D
                for hdu in hdul:
                    if (hasattr(hdu, 'data') and hdu.data is not None and
                        hasattr(hdu.data, 'ndim') and hdu.data.ndim == 2):
                        data = np.array(hdu.data, dtype=float)

                        # Remove NaN/inf
                        if np.any(~np.isfinite(data)):
                            data[~np.isfinite(data)] = np.nanmedian(data[np.isfinite(data)])

                        return data

                raise RuntimeError(f"Nenhuma imagem 2D encontrada em {fits_path}")

        except Exception as e:
            raise RuntimeError(f"Erro ao carregar FITS: {str(e)}")

    def normalize_for_rgb(self, arr):
        """
        Normaliza array para composição RGB

        Args:
            arr: Array numpy

        Returns:
            Array normalizado entre 0 e 1
        """
        try:
            norm = ImageNormalize(arr, interval=ZScaleInterval(), stretch=AsinhStretch())
            return np.clip(norm(arr), 0, 1)
        except Exception as e:
            # Fallback para normalização simples
            arr_min, arr_max = np.percentile(arr[np.isfinite(arr)], [1, 99])
            return np.clip((arr - arr_min) / (arr_max - arr_min), 0, 1)

    def make_rgb(self, r_arr, g_arr, b_arr):
        """
        Cria composição RGB a partir de três arrays

        Args:
            r_arr, g_arr, b_arr: Arrays dos canais R, G, B

        Returns:
            Array RGB uint8
        """
        # Equalizar tamanhos das imagens se necessário
        arrays = [r_arr, g_arr, b_arr]
        shapes = [arr.shape for arr in arrays]

        # Encontrar tamanho mínimo
        min_shape = (min(s[0] for s in shapes), min(s[1] for s in shapes))

        # Recortar para tamanho mínimo
        if not all(s == min_shape for s in shapes):
            print(f"⚠️  Equalizando tamanhos: {shapes} → {min_shape}")
            arrays = [arr[:min_shape[0], :min_shape[1]] for arr in arrays]
            r_arr, g_arr, b_arr = arrays

        r = self.normalize_for_rgb(r_arr)
        g = self.normalize_for_rgb(g_arr)
        b = self.normalize_for_rgb(b_arr)

        rgb = np.dstack([r, g, b])
        return (np.clip(rgb, 0, 1) * 255).astype(np.uint8)

    def create_rgb_image(self, target=DEFAULT_TARGET, output_path=None):
        """
        Pipeline completo: busca, download e composição RGB com seleção inteligente

        Args:
            target: Nome do alvo
            output_path: Caminho de saída (opcional)

        Returns:
            Caminho da imagem RGB criada
        """
        print(f"🔍 Buscando dados para {target}...")

        if self.use_smart_selection:
            # Usar seleção inteligente
            print("🧠 Usando seleção inteligente de dados...")
            result = self.selector.analyze_observations(target)
            
            if 'error' in result:
                print(f"⚠️  Seleção inteligente falhou: {result['error']}")
                print("🔄 Voltando para método tradicional...")
                return self._create_rgb_traditional(target, output_path)
            
            # Usar a melhor recomendação RGB
            recommendations = result.get('recommendations', [])
            rgb_recommendation = None
            
            for rec in recommendations:
                if rec['type'] == 'RGB Completo':
                    rgb_recommendation = rec
                    break
            
            if rgb_recommendation:
                print(f"✨ Usando recomendação: {rgb_recommendation['type']}")
                try:
                    return self._create_rgb_from_recommendation(target, rgb_recommendation, output_path)
                except Exception as e:
                    print(f"⚠️  Erro na recomendação inteligente: {e}")
                    print("🔄 Voltando para método tradicional...")
                    return self._create_rgb_traditional(target, output_path)
            else:
                print("⚠️  Nenhuma recomendação RGB encontrada")
                print("🔄 Voltando para método tradicional...")
                return self._create_rgb_traditional(target, output_path)
        else:
            return self._create_rgb_traditional(target, output_path)

    def _create_rgb_traditional(self, target, output_path=None):
        """Método tradicional de criação RGB"""
        
        # Busca produtos
        products = self.search_hst_products(target)

        if len(products) == 0:
            raise RuntimeError(f"Nenhum produto encontrado para {target}")

        # Seleciona melhores produtos por canal
        choices = {}
        for channel, wishlist in PREFERRED_FILTERS.items():
            hit = self.pick_best_by_filters(products, wishlist)
            if hit is not None:
                choices[channel] = hit

        if len(choices) == 0:
            raise RuntimeError("Nenhum filtro compatível encontrado")

        return self._process_rgb_choices(target, choices, output_path)

    def _create_rgb_from_recommendation(self, target, recommendation, output_path=None):
        """Cria RGB a partir de recomendação inteligente"""
        
        rgb_obs = recommendation['observations']
        
        print(f"📥 Baixando {len(rgb_obs)} arquivos FITS recomendados...")
        
        # Converter observações para produtos e baixar
        paths = {}
        for channel, obs_data in rgb_obs.items():
            print(f"  Baixando canal {channel} ({obs_data['instrument']}, {obs_data['filters']})...")
            
            # Buscar produtos específicos para esta observação
            try:
                obs_id = obs_data['obs_id']
                obs_products = self.get_products_for_observation(obs_id)
                
                if obs_products and len(obs_products) > 0:
                    # Escolher melhor produto (drizzled se disponível)
                    best_product = self.select_best_product(obs_products)
                    p = self.download_product(best_product, self.download_dir)
                    paths[channel] = p
                else:
                    print(f"    ⚠️  Nenhum produto encontrado para {obs_id}")
                    
            except Exception as e:
                print(f"    ❌ Erro no canal {channel}: {e}")
                continue
        
        if len(paths) < 2:
            raise RuntimeError("Não foi possível baixar dados suficientes")
        
        return self._process_rgb_paths(target, paths, output_path)

    def get_products_for_observation(self, obs_id):
        """Busca produtos para uma observação específica"""
        try:
            # Buscar observação específica
            obs = Observations.query_criteria(obs_id=obs_id)
            if len(obs) > 0:
                products = Observations.get_product_list(obs)
                # Filtrar produtos científicos
                science_products = products[products['productType'] == 'SCIENCE']
                return science_products
        except Exception as e:
            print(f"Erro ao buscar produtos para {obs_id}: {e}")
        
        return None

    def select_best_product(self, products):
        """Seleciona o melhor produto da lista"""
        # Priorizar produtos drizzled
        for product_type in ['DRZ', 'DRC', 'FLT', 'FLC']:
            for _, product in products.iterrows():
                if product_type in str(product.get('productSubGroupDescription', '')):
                    return product
        
        # Se não encontrar drizzled, usar o primeiro
        return products.iloc[0] if len(products) > 0 else None

    def _process_rgb_choices(self, target, choices, output_path):
        """Processa escolhas RGB (método comum)"""
        
        print(f"📥 Baixando {len(choices)} arquivos FITS...")

        # Baixa os arquivos selecionados
        paths = {}
        for ch, row in choices.items():
            print(f"  Baixando canal {ch}...")
            p = self.download_product(row, self.download_dir)
            paths[ch] = p

        return self._process_rgb_paths(target, paths, output_path)

    def _process_rgb_paths(self, target, paths, output_path):
        """Processa caminhos RGB em imagem final"""
        
        print("🔬 Carregando imagens...")

        # Carrega arrays
        arrays = {ch: self.load_primary_image_hdu(p) for ch, p in paths.items()}

        # Se faltar algum canal, duplica de outro
        for ch in ["R", "G", "B"]:
            if ch not in arrays:
                arrays[ch] = next(iter(arrays.values()))
                print(f"⚠️  Canal {ch} faltando, usando fallback")

        print("🎨 Criando composição RGB...")

        # Cria RGB
        rgb = self.make_rgb(arrays["R"], arrays["G"], arrays["B"])

        # Define caminho de saída
        if output_path is None:
            output_path = self.download_dir / f"{target.replace(' ', '_')}_rgb.png"

        # Salva PNG
        plt.figure(figsize=(10, 10))
        plt.axis("off")
        plt.imshow(rgb)
        plt.tight_layout()
        plt.savefig(output_path, dpi=150, bbox_inches="tight", pad_inches=0)
        plt.close()
        
        # Converter automaticamente para 16:9 se solicitado
        if hasattr(self, 'auto_16_9') and self.auto_16_9:
            try:
                from converter_16_9 import processar_imagem_16_9
                name, ext = str(output_path).rsplit('.', 1)
                output_16_9 = f"{name}_16x9.{ext}"
                processar_imagem_16_9(str(output_path), output_16_9, target_width=1920)
                print(f"🎬 Versão 16:9 criada: {output_16_9}")
            except Exception as e:
                print(f"⚠️  Erro na conversão 16:9: {e}")

        print(f"✅ RGB salvo em: {output_path}")

        return output_path
