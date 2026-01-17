#!/usr/bin/env python3
"""
Script de teste básico para verificar funcionalidades do Hubble RGB Processor
"""

import sys
from pathlib import Path

# Adiciona o diretório atual ao path
# Adiciona o diretório src ao path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

def test_imports():
    """Testa se todos os módulos podem ser importados"""
    try:
        from config import OPENROUTER_API_KEY, DEFAULT_TARGET
        from hubble_processor import HubbleProcessor
        from openrouter_client import OpenRouterClient

        print("✅ Imports bem-sucedidos")
        print(f"   - API Key: {'Configurada' if OPENROUTER_API_KEY else 'Não configurada'}")
        print(f"   - Target padrão: {DEFAULT_TARGET}")

        return True
    except Exception as e:
        print(f"❌ Erro nos imports: {e}")
        return False

def test_initialization():
    """Testa inicialização dos objetos principais"""
    try:
        from hubble_processor import HubbleProcessor
        from openrouter_client import OpenRouterClient

        processor = HubbleProcessor()
        client = OpenRouterClient()

        print("✅ Objetos inicializados com sucesso")
        print(f"   - Processor criado: {type(processor).__name__}")
        print(f"   - Client criado: {type(client).__name__}")

        return True
    except Exception as e:
        print(f"❌ Erro na inicialização: {e}")
        return False

def test_config_values():
    """Testa valores de configuração"""
    try:
        from config import PREFERRED_FILTERS, DRIZZLED_TAGS, SUPPORTED_INSTRUMENTS

        print("✅ Configurações carregadas")
        print(f"   - Filtros R: {PREFERRED_FILTERS['R'][:3]}...")
        print(f"   - Tipos drizzled: {DRIZZLED_TAGS['productSubGroupDescription']}")
        print(f"   - Instrumentos: {SUPPORTED_INSTRUMENTS}")

        return True
    except Exception as e:
        print(f"❌ Erro nas configurações: {e}")
        return False

def main():
    """Função principal de teste"""
    print("🔭 Testando Hubble RGB Processor")
    print("=" * 50)

    tests = [
        ("Imports", test_imports),
        ("Inicialização", test_initialization),
        ("Configurações", test_config_values)
    ]

    passed = 0
    total = len(tests)

    for test_name, test_func in tests:
        print(f"\n🧪 Testando {test_name}...")
        if test_func():
            passed += 1
        print()

    print("=" * 50)
    print(f"📊 Resultado: {passed}/{total} testes passaram")

    if passed == total:
        print("🎉 Todos os testes básicos passaram!")
        print("\n🚀 Pronto para executar a aplicação:")
        print("   python app.py")
    else:
        print("⚠️  Alguns testes falharam. Verifique os erros acima.")

    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
