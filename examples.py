#!/usr/bin/env python3
"""
Exemplos de uso do Hubble RGB Processor
Execute este script para testar funcionalidades individuais
"""

import sys
from pathlib import Path

# Adiciona o diretório atual ao path
sys.path.insert(0, str(Path(__file__).parent))

def exemplo_basico():
    """Exemplo básico de processamento do Hubble"""
    print("🌌 Exemplo Básico - Processamento M42")
    print("-" * 40)

    try:
        from hubble_processor import HubbleProcessor

        processor = HubbleProcessor()

        # Processa M42 (Nebulosa de Órion)
        print("Processando M42...")
        rgb_path = processor.create_rgb_image("M42")

        print(f"✅ Sucesso! Imagem salva em: {rgb_path}")

        return rgb_path

    except Exception as e:
        print(f"❌ Erro: {e}")
        return None

def exemplo_enhancement():
    """Exemplo de enhancement com IA"""
    print("\n🤖 Exemplo Enhancement IA")
    print("-" * 40)

    try:
        from openrouter_client import OpenRouterClient

        client = OpenRouterClient()

        # Assume que existe uma imagem RGB
        rgb_path = "hst_downloads/M42_rgb.png"
        if not Path(rgb_path).exists():
            print("❌ Imagem RGB não encontrada. Execute exemplo_basico() primeiro.")
            return None

        print("Aplicando enhancement...")
        enhanced_path = client.enhance_image(
            rgb_path,
            prompt="Realce a nebulosidade rosa e azul, preserve estrelas pontuais"
        )

        print(f"✅ Sucesso! Imagem enhanced salva em: {enhanced_path}")

        return enhanced_path

    except Exception as e:
        print(f"❌ Erro: {e}")
        return None

def exemplo_geracao():
    """Exemplo de geração a partir de prompt"""
    print("\n🎨 Exemplo Geração por Prompt")
    print("-" * 40)

    try:
        from openrouter_client import OpenRouterClient

        client = OpenRouterClient()

        prompt = """
        Crie uma imagem de uma galáxia espiral vista de perfil,
        com braços espirais bem definidos e núcleo brilhante,
        em estilo de imagem astronômica profissional.
        """

        print("Gerando imagem...")
        generated_path = client.generate_from_prompt(prompt)

        print(f"✅ Sucesso! Imagem gerada salva em: {generated_path}")

        return generated_path

    except Exception as e:
        print(f"❌ Erro: {e}")
        return None

def exemplo_alvos_populares():
    """Exemplo com alvos populares"""
    print("\n⭐ Exemplos com Alvos Populares")
    print("-" * 40)

    alvos = [
        ("M42", "Nebulosa de Órion"),
        ("NGC 1300", "Galáxia espiral barrada"),
        ("M51", "Galáxia do Remoinho"),
        ("NGC 253", "Galáxia do Escultor")
    ]

    try:
        from hubble_processor import HubbleProcessor

        processor = HubbleProcessor()

        for alvo, descricao in alvos:
            print(f"\n🎯 Processando {alvo} - {descricao}")
            try:
                rgb_path = processor.create_rgb_image(alvo)
                print(f"   ✅ Sucesso: {rgb_path}")
            except Exception as e:
                print(f"   ❌ Erro: {e}")

    except Exception as e:
        print(f"❌ Erro geral: {e}")

def menu():
    """Menu interativo de exemplos"""
    print("🔭 Hubble RGB Processor - Exemplos")
    print("=" * 50)
    print("1. Exemplo Básico (M42)")
    print("2. Enhancement com IA")
    print("3. Geração por Prompt")
    print("4. Alvos Populares")
    print("5. Executar Todos")
    print("0. Sair")
    print("=" * 50)

    while True:
        try:
            opcao = input("Escolha uma opção (0-5): ").strip()

            if opcao == "0":
                print("👋 Até logo!")
                break
            elif opcao == "1":
                exemplo_basico()
            elif opcao == "2":
                exemplo_enhancement()
            elif opcao == "3":
                exemplo_geracao()
            elif opcao == "4":
                exemplo_alvos_populares()
            elif opcao == "5":
                exemplo_basico()
                exemplo_enhancement()
                exemplo_geracao()
                exemplo_alvos_populares()
            else:
                print("❌ Opção inválida. Tente novamente.")

            print("\n" + "=" * 50)

        except KeyboardInterrupt:
            print("\n👋 Execução interrompida pelo usuário")
            break
        except Exception as e:
            print(f"❌ Erro inesperado: {e}")

def main():
    """Função principal"""
    if len(sys.argv) > 1:
        # Execução direta de exemplo específico
        exemplo = sys.argv[1].lower()

        if exemplo == "basico":
            exemplo_basico()
        elif exemplo == "enhancement":
            exemplo_enhancement()
        elif exemplo == "geracao":
            exemplo_geracao()
        elif exemplo == "alvos":
            exemplo_alvos_populares()
        else:
            print("❌ Exemplo não encontrado. Use: basico, enhancement, geracao, ou alvos")
    else:
        # Menu interativo
        menu()

if __name__ == "__main__":
    main()
