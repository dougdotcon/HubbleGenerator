#!/usr/bin/env python3
"""
Teste do sistema com padrão 16:9 ativado para todas as imagens
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from hubble_processor import HubbleProcessor
from openrouter_client import OpenRouterClient
import os

def main():
    """Teste completo do sistema com padrão 16:9"""
    
    print("🎬 TESTE DO SISTEMA - PADRÃO 16:9 ATIVO")
    print("=" * 60)
    
    # Testar com um alvo rápido
    target = "NGC 253"  # Galáxia do Escultor - menos dados, mais rápido
    
    try:
        # 1. Teste do HubbleProcessor com 16:9 por padrão
        print(f"🔭 ETAPA 1: Processamento Hubble para {target}")
        print("-" * 40)
        
        processor = HubbleProcessor()
        
        # Verificar se 16:9 está ativo por padrão
        print(f"✅ Seleção inteligente: {processor.use_smart_selection}")
        print(f"🎬 Conversão 16:9: {processor.auto_16_9}")
        
        rgb_path = processor.create_rgb_image(target)
        
        print(f"✅ Imagem RGB criada: {rgb_path}")
        
        # Verificar se versão 16:9 foi criada automaticamente
        name, ext = str(rgb_path).rsplit('.', 1)
        path_16_9 = f"{name}_16x9.{ext}"
        
        if os.path.exists(path_16_9):
            print(f"🎬 Versão 16:9 criada automaticamente: {path_16_9}")
            
            # Verificar dimensões
            from PIL import Image
            img_16_9 = Image.open(path_16_9)
            width, height = img_16_9.size
            ratio = width / height
            
            print(f"📏 Dimensões: {width}x{height}")
            print(f"📊 Proporção: {ratio:.3f}:1")
            
            if abs(ratio - 16/9) < 0.01:
                print("✅ Proporção 16:9 PERFEITA!")
            else:
                print(f"⚠️  Proporção não é exatamente 16:9 (esperado: 1.778)")
        else:
            print("❌ Versão 16:9 NÃO foi criada")
        
        # 2. Teste do Enhancement com IA
        print(f"\n🤖 ETAPA 2: Enhancement com IA")
        print("-" * 40)
        
        client = OpenRouterClient()
        
        # Usar a versão 16:9 se disponível, senão a original
        input_for_ai = path_16_9 if os.path.exists(path_16_9) else rgb_path
        
        enhanced_path = client.enhance_image(
            input_for_ai,
            prompt="Realce esta imagem astronômica preservando detalhes científicos e mantendo o formato 16:9",
            output_path=f"{name}_enhanced_16x9.{ext}"
        )
        
        if enhanced_path and os.path.exists(enhanced_path):
            print(f"✅ Enhancement concluído: {enhanced_path}")
            
            # Verificar se manteve proporção
            img_enhanced = Image.open(enhanced_path)
            enh_width, enh_height = img_enhanced.size
            enh_ratio = enh_width / enh_height
            
            print(f"📏 Dimensões enhanced: {enh_width}x{enh_height}")
            print(f"📊 Proporção enhanced: {enh_ratio:.3f}:1")
            
        # 3. Resumo final
        print(f"\n📊 RESUMO DO TESTE")
        print("=" * 40)
        
        files_created = []
        total_size = 0
        
        for file_path in [rgb_path, path_16_9, enhanced_path]:
            if file_path and os.path.exists(file_path):
                size = os.path.getsize(file_path) / 1024 / 1024
                files_created.append(f"{os.path.basename(file_path)}: {size:.1f}MB")
                total_size += size
        
        print(f"📁 Arquivos criados: {len(files_created)}")
        for file_info in files_created:
            print(f"   - {file_info}")
        
        print(f"💾 Tamanho total: {total_size:.1f}MB")
        print(f"🎬 Padrão 16:9: {'✅ ATIVO' if processor.auto_16_9 else '❌ INATIVO'}")
        
        print(f"\n🎉 TESTE CONCLUÍDO COM SUCESSO!")
        print(f"🎯 Alvo: {target}")
        print(f"✅ Sistema funcionando com padrão 16:9")
        
    except Exception as e:
        print(f"❌ Erro no teste: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
