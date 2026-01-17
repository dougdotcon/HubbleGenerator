#!/usr/bin/env python3
"""
Teste do sistema integrado com seleção inteligente
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from hubble_processor import HubbleProcessor

def main():
    """Teste do sistema completo com seleção inteligente"""
    
    print("🧠 TESTE DO SISTEMA INTELIGENTE")
    print("=" * 50)
    
    # Criar processador com seleção inteligente
    processor = HubbleProcessor()
    processor.use_smart_selection = True
    processor.auto_16_9 = True
    
    # Testar com NGC 1300 (menos dados, mais rápido)
    target = "NGC 1300"
    
    try:
        print(f"🎯 Processando {target} com seleção inteligente...")
        
        rgb_path = processor.create_rgb_image(target)
        
        print(f"\n✅ SUCESSO!")
        print(f"📁 Imagem RGB: {rgb_path}")
        
        # Verificar se versão 16:9 foi criada
        import os
        name, ext = str(rgb_path).rsplit('.', 1)
        path_16_9 = f"{name}_16x9.{ext}"
        
        if os.path.exists(path_16_9):
            print(f"🎬 Versão 16:9: {path_16_9}")
        
        print(f"\n🎉 Sistema inteligente funcionando perfeitamente!")
        
    except Exception as e:
        print(f"❌ Erro: {e}")
        
        # Tentar com seleção tradicional
        print(f"\n🔄 Tentando com método tradicional...")
        processor.use_smart_selection = False
        
        try:
            rgb_path = processor.create_rgb_image(target)
            print(f"✅ Método tradicional funcionou: {rgb_path}")
        except Exception as e2:
            print(f"❌ Método tradicional também falhou: {e2}")
            import traceback
            traceback.print_exc()

if __name__ == "__main__":
    main()
