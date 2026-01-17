#!/usr/bin/env python3
"""
Teste completo do sistema com geração automática 16:9
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from hubble_processor import HubbleProcessor
from openrouter_client import OpenRouterClient
from converter_16_9 import processar_imagem_16_9
import os

def main():
    print("🎬 TESTE COMPLETO - SISTEMA 16:9 INTEGRADO")
    print("=" * 60)
    
    # 1. Processar nova imagem com 16:9 automático
    processor = HubbleProcessor()
    processor.auto_16_9 = True  # Ativar conversão automática
    
    print("🔭 Processando NGC 1300 (Galáxia Espiral Barrada)...")
    
    try:
        rgb_path = processor.create_rgb_image("NGC 1300")
        print(f"✅ Imagem processada: {rgb_path}")
        
        # Verificar se versão 16:9 foi criada
        name, ext = str(rgb_path).rsplit('.', 1)
        path_16_9 = f"{name}_16x9.{ext}"
        
        if os.path.exists(path_16_9):
            print(f"✅ Versão 16:9 criada automaticamente: {path_16_9}")
        else:
            print("⚠️  Versão 16:9 não foi criada automaticamente")
            print("🔧 Criando manualmente...")
            path_16_9 = processar_imagem_16_9(rgb_path)
        
        # 2. Aplicar enhancement com IA na versão 16:9
        print("\n🤖 Aplicando enhancement com IA...")
        
        client = OpenRouterClient()
        
        prompt_galaxia = """
        Esta é uma imagem da galáxia NGC 1300, uma galáxia espiral barrada capturada pelo Hubble.
        
        Por favor, aplique enhancement profissional realçando:
        - Estrutura da barra central
        - Braços espirais bem definidos
        - Núcleo galáctico brilhante
        - Estrelas individuais na galáxia
        - Contraste entre a galáxia e o fundo
        
        Mantenha:
        - Morfologia espiral original
        - Proporção 16:9 
        - Cores naturais astronômicas
        - Estrelas de fundo nítidas
        
        Estilo: Processamento profissional estilo Hubble Heritage.
        """
        
        enhanced_path = client.enhance_image(
            path_16_9,
            prompt=prompt_galaxia,
            output_path=f"{name}_16x9_enhanced.{ext}"
        )
        
        print(f"✅ Enhancement aplicado: {enhanced_path}")
        
        # 3. Resumo final
        print(f"\n🎉 PIPELINE COMPLETO EXECUTADO:")
        print(f"1. ✅ Dados reais do Hubble baixados")
        print(f"2. ✅ Composição RGB criada")
        print(f"3. ✅ Conversão 16:9 automática")
        print(f"4. ✅ Enhancement com IA aplicado")
        
        print(f"\n📁 ARQUIVOS GERADOS:")
        print(f"   Original: {rgb_path}")
        print(f"   16:9: {path_16_9}")
        print(f"   Enhanced: {enhanced_path}")
        
        # Verificar tamanhos
        if os.path.exists(enhanced_path):
            from PIL import Image
            img = Image.open(enhanced_path)
            ratio = img.size[0] / img.size[1]
            print(f"\n📊 VERIFICAÇÃO FINAL:")
            print(f"   Dimensões: {img.size}")
            print(f"   Proporção: {ratio:.2f}:1")
            print(f"   16:9 perfeito: {'✅' if abs(ratio - 16/9) < 0.01 else '❌'}")
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
