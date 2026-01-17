#!/usr/bin/env python3
"""
Teste rápido do classificador de dados do Hubble
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from hubble_data_classifier import HubbleDataClassifier

def main():
    """Teste com um alvo específico"""
    
    classifier = HubbleDataClassifier()
    
    print("🔍 TESTE RÁPIDO DO CLASSIFICADOR")
    print("=" * 50)
    
    # Testar apenas M42 para começar
    target = "M42"
    
    try:
        # Analisar observações (limitando para teste)
        print(f"Analisando {target}...")
        df_analysis = classifier.analyze_target_observations(target, radius="0.01 deg")
        
        if df_analysis is not None:
            print(f"✅ Análise concluída: {len(df_analysis)} observações")
            
            # Mostrar primeiras observações
            print(f"\n📊 PRIMEIRAS 5 OBSERVAÇÕES:")
            print(df_analysis[['instrument', 'filters', 'quality_score', 'rgb_potential']].head())
            
            # Selecionar melhores
            df_best = classifier.get_best_observations(df_analysis, top_n=3)
            
            if df_best is not None:
                print(f"\n⭐ TOP 3 SELECIONADAS:")
                for i, (_, obs) in enumerate(df_best.iterrows(), 1):
                    print(f"   {i}. {obs['instrument']} | {obs['filters']} | Score: {obs['quality_score']}")
            
            # Relatório resumido
            classifier.create_selection_report(target, df_analysis, df_best)
            
        else:
            print("❌ Nenhuma observação encontrada")
            
    except Exception as e:
        print(f"❌ Erro: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
