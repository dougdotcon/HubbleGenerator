#!/usr/bin/env python3
"""
Teste do enhancement com IA da imagem M42
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from openrouter_client import OpenRouterClient
import os

def main():
    print("🤖 TESTANDO ENHANCEMENT COM IA")
    print("=" * 50)
    
    # Verificar se a imagem existe
    img_path = "hst_downloads/M42_rgb.png"
    
    if not os.path.exists(img_path):
        print(f"❌ Imagem não encontrada: {img_path}")
        print("Execute primeiro: python teste_rapido.py")
        return
    
    # Inicializar cliente OpenRouter
    try:
        client = OpenRouterClient()
        print("✅ Cliente OpenRouter inicializado")
    except Exception as e:
        print(f"❌ Erro ao inicializar cliente: {e}")
        return
    
    # Prompt especializado para nebulosas
    prompt_nebulosa = """
    Esta é uma imagem da Nebulosa de Órion (M42) capturada pelo Hubble Space Telescope.
    
    Por favor, aplique enhancement profissional mantendo:
    - Morfologia original da nebulosa
    - Estrelas pontuais nítidas
    - Gradiente natural de cores (azul para regiões ionizadas, rosa/vermelho para hidrogênio)
    - Detalhes sutis nas regiões mais escuras
    
    Ajuste:
    - Contraste para realçar estruturas filamentares
    - Saturação moderada das cores nebulares
    - Brilho das regiões centrais sem saturar
    - Preserve o fundo estrelado
    
    Estilo: Processamento astronômico profissional, similar às imagens oficiais do Hubble.
    """
    
    print("🎨 Aplicando enhancement especializado...")
    print(f"📝 Prompt: {len(prompt_nebulosa)} caracteres")
    
    try:
        # Aplicar enhancement
        enhanced_path = client.enhance_image(
            img_path, 
            prompt=prompt_nebulosa,
            output_path="hst_downloads/M42_enhanced.png"
        )
        
        print(f"✅ Enhancement concluído!")
        print(f"📁 Imagem enhanced salva: {enhanced_path}")
        
        # Comparar tamanhos
        original_size = os.path.getsize(img_path) / 1024 / 1024
        enhanced_size = os.path.getsize(enhanced_path) / 1024 / 1024
        
        print(f"\n📊 Comparação:")
        print(f"  Original: {original_size:.1f} MB")
        print(f"  Enhanced: {enhanced_size:.1f} MB")
        
        print(f"\n🎉 Sucesso! Agora você tem:")
        print(f"  1. Imagem original: {img_path}")
        print(f"  2. Imagem enhanced: {enhanced_path}")
        
    except Exception as e:
        print(f"❌ Erro no enhancement: {e}")
        print("💡 Verifique:")
        print("  - Conexão com internet")
        print("  - Chave da API OpenRouter")
        print("  - Tamanho da imagem (< 20MB)")

if __name__ == "__main__":
    main()
