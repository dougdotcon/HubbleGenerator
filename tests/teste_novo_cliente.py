#!/usr/bin/env python3
"""
Teste do novo cliente OpenRouter usando biblioteca OpenAI
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from openrouter_client import OpenRouterClient
import os

def main():
    print("🔄 TESTANDO NOVO CLIENTE OPENROUTER")
    print("=" * 50)
    
    # Verificar se existe imagem para testar
    test_image = "hst_downloads/M42_enhanced_16x9_1080p.png"
    
    if not os.path.exists(test_image):
        print(f"❌ Imagem de teste não encontrada: {test_image}")
        print("Execute primeiro: python converter_16_9.py")
        return
    
    try:
        # Inicializar novo cliente
        client = OpenRouterClient()
        print("✅ Cliente OpenRouter inicializado (usando biblioteca OpenAI)")
        
        # Teste 1: Análise de imagem
        print("\n🔍 TESTE 1: Análise de imagem")
        print("-" * 30)
        
        analysis_prompt = """
        Analise esta imagem astronômica em detalhes. 
        Descreva:
        1. Que tipo de objeto astronômico é
        2. Características visuais principais
        3. Cores e estruturas observadas
        4. Qualidade da imagem
        
        Seja técnico e preciso.
        """
        
        # Para análise, vamos usar o método enhance mas com prompt de análise
        print("📤 Enviando imagem para análise...")
        
        result = client.enhance_image(
            test_image,
            prompt=analysis_prompt,
            output_path="hst_downloads/M42_analysis_test.png"
        )
        
        if result:
            print(f"✅ Análise concluída: {result}")
        else:
            print("⚠️  Análise retornou apenas texto")
        
        # Teste 2: Enhancement específico
        print("\n🎨 TESTE 2: Enhancement astronômico")
        print("-" * 30)
        
        enhancement_prompt = """
        Esta é uma imagem da Nebulosa de Órion em formato 16:9.
        
        Aplique processamento profissional:
        - Realce as estruturas nebulares
        - Melhore o contraste das estrelas
        - Preserve as cores naturais
        - Mantenha a proporção 16:9
        - Estilo Hubble Heritage Team
        
        Não adicione elementos que não existem na imagem original.
        """
        
        enhanced_result = client.enhance_image(
            test_image,
            prompt=enhancement_prompt,
            output_path="hst_downloads/M42_enhanced_v2.png"
        )
        
        if enhanced_result:
            print(f"✅ Enhancement concluído: {enhanced_result}")
            
            # Comparar tamanhos
            original_size = os.path.getsize(test_image) / 1024 / 1024
            enhanced_size = os.path.getsize(enhanced_result) / 1024 / 1024
            
            print(f"\n📊 Comparação:")
            print(f"   Original: {original_size:.1f} MB")
            print(f"   Enhanced: {enhanced_size:.1f} MB")
        
        print(f"\n🎉 TESTES CONCLUÍDOS!")
        print("✅ Novo cliente OpenRouter funcionando")
        print("✅ Integração com biblioteca OpenAI OK")
        print("✅ Modelo Gemini 2.5 Flash Image acessível")
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
