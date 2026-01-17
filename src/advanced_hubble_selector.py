#!/usr/bin/env python3
"""
Seletor avançado de dados do Hubble com análise inteligente de produtos
"""

import numpy as np
import pandas as pd
from astroquery.mast import Observations
from collections import defaultdict, Counter
import json

class AdvancedHubbleSelector:
    """Seletor avançado com análise de produtos e combinações RGB otimizadas"""
    
    def __init__(self):
        # Mapeamento otimizado para RGB astronômico
        self.rgb_mapping = {
            'R': {
                'primary': ['F814W', 'F775W', 'F850LP'],    # Infravermelho próximo
                'secondary': ['F658N', 'F673N', 'F625W'],   # H-alpha, SII
                'weight': 3.0
            },
            'G': {
                'primary': ['F606W', 'F555W', 'F547M'],     # Verde/amarelo
                'secondary': ['F656N', 'F502N'],            # H-alpha, OIII
                'weight': 2.5
            },
            'B': {
                'primary': ['F475W', 'F438W', 'F435W'],     # Azul
                'secondary': ['F336W', 'F275W'],            # UV
                'weight': 2.0
            }
        }
        
        self.instrument_scores = {
            'WFC3/UVIS': 10, 'WFC3/IR': 9, 'ACS/WFC': 8, 'ACS/HRC': 7,
            'WFPC2': 6, 'NICMOS': 5, 'FOC': 4, 'WF/PC-1': 3
        }

    def analyze_target_for_rgb(self, target, radius="0.02 deg", max_obs=500):
        """
        Análise focada em encontrar as melhores combinações RGB
        
        Args:
            target: Nome do alvo
            radius: Raio de busca
            max_obs: Máximo de observações para analisar
            
        Returns:
            Dict com análise completa e recomendações
        """
        print(f"🎯 ANÁLISE RGB AVANÇADA: {target}")
        print("=" * 50)
        
        # Buscar observações
        obs = Observations.query_object(target, radius=radius)
        hst_obs = obs[obs['obs_collection'] == 'HST']
        
        if len(hst_obs) == 0:
            return {'error': 'Nenhuma observação HST encontrada'}
        
        print(f"📡 Total de observações HST: {len(hst_obs)}")
        
        # Limitar para performance
        if len(hst_obs) > max_obs:
            hst_obs = hst_obs[:max_obs]
            print(f"⚡ Limitando análise a {max_obs} observações")
        
        # Buscar produtos para cada observação
        print("🔍 Analisando produtos disponíveis...")
        
        rgb_candidates = {'R': [], 'G': [], 'B': []}
        all_products = []
        
        # Processar em lotes para eficiência
        batch_size = 50
        for i in range(0, len(hst_obs), batch_size):
            batch = hst_obs[i:i+batch_size]
            try:
                products = Observations.get_product_list(batch)
                
                # Filtrar produtos científicos
                science_products = products[products['productType'] == 'SCIENCE']
                
                for _, product in science_products.iterrows():
                    product_info = self.analyze_product(product)
                    if product_info:
                        all_products.append(product_info)
                        
                        # Classificar para RGB
                        rgb_channel = self.classify_for_rgb(product_info)
                        if rgb_channel:
                            rgb_candidates[rgb_channel].append(product_info)
                
            except Exception as e:
                print(f"⚠️  Erro no lote {i//batch_size + 1}: {e}")
                continue
        
        print(f"✅ Analisados {len(all_products)} produtos científicos")
        
        # Criar recomendações RGB
        recommendations = self.create_rgb_recommendations(rgb_candidates)
        
        # Estatísticas
        stats = self.generate_statistics(all_products, rgb_candidates)
        
        return {
            'target': target,
            'total_products': len(all_products),
            'rgb_candidates': {k: len(v) for k, v in rgb_candidates.items()},
            'recommendations': recommendations,
            'statistics': stats,
            'all_products': all_products[:20]  # Top 20 para visualização
        }

    def analyze_product(self, product):
        """Analisa um produto individual"""
        try:
            product_dict = dict(product) if hasattr(product, '__iter__') else product
            
            # Extrair informações essenciais
            info = {
                'obs_id': product_dict.get('obs_id', ''),
                'productFilename': product_dict.get('productFilename', ''),
                'productType': product_dict.get('productType', ''),
                'productSubGroupDescription': product_dict.get('productSubGroupDescription', ''),
                'filters': product_dict.get('filters', ''),
                'instrument_name': product_dict.get('instrument_name', ''),
                'size': product_dict.get('size', 0),
                'dataURI': product_dict.get('dataURI', ''),
            }
            
            # Calcular score de qualidade
            info['quality_score'] = self.calculate_product_score(info)
            
            return info
            
        except Exception as e:
            return None

    def classify_for_rgb(self, product_info):
        """Classifica produto para canal RGB"""
        filters = str(product_info.get('filters', ''))
        if not filters or filters == 'nan':
            return None
        
        # Verificar cada canal RGB
        for channel, config in self.rgb_mapping.items():
            # Verificar filtros primários
            if any(f in filters for f in config['primary']):
                return channel
            # Verificar filtros secundários
            elif any(f in filters for f in config['secondary']):
                return channel
        
        return None

    def calculate_product_score(self, product_info):
        """Calcula score de qualidade do produto"""
        score = 0
        
        # Score do instrumento
        instrument = product_info.get('instrument_name', '')
        score += self.instrument_scores.get(instrument, 0)
        
        # Bonus para produtos drizzled
        subgroup = product_info.get('productSubGroupDescription', '')
        if subgroup in ['DRZ', 'DRC']:
            score += 5
        
        # Bonus por tamanho (arquivos maiores geralmente são melhores)
        size = product_info.get('size', 0)
        if size > 100_000_000:  # > 100MB
            score += 3
        elif size > 50_000_000:  # > 50MB
            score += 2
        elif size > 10_000_000:  # > 10MB
            score += 1
        
        # Classificação por filtro
        filters = str(product_info.get('filters', ''))
        for channel, config in self.rgb_mapping.items():
            if any(f in filters for f in config['primary']):
                score += config['weight']
                break
            elif any(f in filters for f in config['secondary']):
                score += config['weight'] * 0.7
                break
        
        return round(score, 2)

    def create_rgb_recommendations(self, rgb_candidates):
        """Cria recomendações inteligentes para RGB"""
        recommendations = []
        
        # Ordenar candidatos por score
        for channel in ['R', 'G', 'B']:
            rgb_candidates[channel].sort(key=lambda x: x['quality_score'], reverse=True)
        
        # Estratégia 1: Melhor score geral
        if all(rgb_candidates[ch] for ch in ['R', 'G', 'B']):
            rec1 = {
                'strategy': 'Máxima Qualidade',
                'description': 'Produtos com maior score de qualidade individual',
                'products': {
                    'R': rgb_candidates['R'][0],
                    'G': rgb_candidates['G'][0], 
                    'B': rgb_candidates['B'][0]
                },
                'total_score': sum(rgb_candidates[ch][0]['quality_score'] for ch in ['R', 'G', 'B']),
                'priority': 1
            }
            recommendations.append(rec1)
        
        # Estratégia 2: Mesmo instrumento (consistência)
        same_instrument_sets = self.find_same_instrument_sets(rgb_candidates)
        for i, inst_set in enumerate(same_instrument_sets[:2]):
            rec = {
                'strategy': f'Mesmo Instrumento ({inst_set["instrument"]})',
                'description': 'Produtos do mesmo instrumento para máxima consistência',
                'products': inst_set['products'],
                'total_score': inst_set['total_score'],
                'priority': 2 + i
            }
            recommendations.append(rec)
        
        return sorted(recommendations, key=lambda x: x['total_score'], reverse=True)

    def find_same_instrument_sets(self, rgb_candidates):
        """Encontra conjuntos RGB do mesmo instrumento"""
        instrument_sets = []
        
        # Mapear produtos por instrumento
        by_instrument = defaultdict(lambda: {'R': [], 'G': [], 'B': []})
        
        for channel, products in rgb_candidates.items():
            for product in products:
                instrument = product.get('instrument_name', '')
                by_instrument[instrument][channel].append(product)
        
        # Encontrar instrumentos com RGB completo
        for instrument, channels in by_instrument.items():
            if all(channels[ch] for ch in ['R', 'G', 'B']):
                total_score = sum(channels[ch][0]['quality_score'] for ch in ['R', 'G', 'B'])
                
                instrument_sets.append({
                    'instrument': instrument,
                    'products': {ch: channels[ch][0] for ch in ['R', 'G', 'B']},
                    'total_score': total_score
                })
        
        return sorted(instrument_sets, key=lambda x: x['total_score'], reverse=True)

    def generate_statistics(self, all_products, rgb_candidates):
        """Gera estatísticas detalhadas"""
        stats = {}
        
        # Distribuição por instrumento
        instruments = [p.get('instrument_name', '') for p in all_products]
        stats['instruments'] = dict(Counter(instruments).most_common(10))
        
        # Distribuição por filtro
        filters = [p.get('filters', '') for p in all_products if p.get('filters')]
        stats['filters'] = dict(Counter(filters).most_common(15))
        
        # Distribuição por tipo de produto
        types = [p.get('productSubGroupDescription', '') for p in all_products]
        stats['product_types'] = dict(Counter(types).most_common(10))
        
        # Cobertura RGB
        stats['rgb_coverage'] = {
            channel: len(candidates) for channel, candidates in rgb_candidates.items()
        }
        
        return stats

def main():
    """Demonstração do seletor avançado"""
    
    selector = AdvancedHubbleSelector()
    
    # Testar com M42
    target = "M42"
    
    try:
        result = selector.analyze_target_for_rgb(target)
        
        if 'error' in result:
            print(f"❌ {result['error']}")
            return
        
        print(f"\n📊 RESULTADOS PARA {result['target']}")
        print("=" * 60)
        
        # Estatísticas gerais
        print(f"📈 ESTATÍSTICAS:")
        print(f"   Total de produtos: {result['total_products']}")
        print(f"   Candidatos RGB: R={result['rgb_candidates']['R']}, G={result['rgb_candidates']['G']}, B={result['rgb_candidates']['B']}")
        
        # Top instrumentos
        print(f"\n🔬 TOP INSTRUMENTOS:")
        for instrument, count in list(result['statistics']['instruments'].items())[:5]:
            print(f"   {instrument}: {count} produtos")
        
        # Recomendações RGB
        print(f"\n🎨 RECOMENDAÇÕES RGB:")
        for i, rec in enumerate(result['recommendations'][:3], 1):
            print(f"\n   {i}. {rec['strategy']} (Score: {rec['total_score']:.1f})")
            print(f"      {rec['description']}")
            for channel, product in rec['products'].items():
                instrument = product['instrument_name']
                filters = product['filters']
                score = product['quality_score']
                print(f"      {channel}: {instrument} | {filters} | {score}")
        
        print(f"\n✅ Análise concluída! Use as recomendações para download otimizado.")
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
