#!/usr/bin/env python3
"""
Script de inicialização para o Hubble RGB Processor
"""

import sys
import subprocess
from pathlib import Path

# Add src to path
sys.path.append(str(Path(__file__).parent / "src"))

def check_dependencies():
    """Verifica se as dependências estão instaladas"""
    try:
        import astroquery
        import astropy
        import gradio
        import requests
        import scipy
        import skimage
        print("✅ Dependências verificadas")
        return True
    except ImportError as e:
        print(f"❌ Dependência faltando: {e}")
        print("Execute: pip install -r requirements.txt")
        return False

def check_api_key():
    """Verifica se a chave da API está configurada"""
    try:
        from config import OPENROUTER_API_KEY
        if OPENROUTER_API_KEY and len(OPENROUTER_API_KEY) > 10:
            print("✅ API Key configurada")
            return True
        else:
            print("❌ API Key não configurada ou inválida")
            return False
    except ImportError:
        print("❌ Arquivo config.py não encontrado")
        return False

def main():
    """Função principal"""
    print("🔭 Hubble RGB Processor")
    print("=" * 40)

    # Verificações
    if not check_dependencies():
        sys.exit(1)

    if not check_api_key():
        sys.exit(1)

    print("\n🚀 Iniciando aplicação...")

    # Executa a aplicação
    try:
        from app import create_interface
        import gradio as gr

        interface = create_interface()
        interface.launch(
            server_name="0.0.0.0",
            server_port=7860,
            show_api=False,
            share=False
        )
    except KeyboardInterrupt:
        print("\n👋 Aplicação encerrada pelo usuário")
    except Exception as e:
        print(f"\n❌ Erro ao executar aplicação: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
