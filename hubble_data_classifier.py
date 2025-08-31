#!/usr/bin/env python3
"""
Classificador inteligente de dados do Hubble para seleção otimizada
"""

import numpy as np
import pandas as pd
from astroquery.mast import Observations
from collections import defaultdict
import matplotlib.pyplot as plt
from datetime import datetime

class HubbleDataClassifier:
    """Classificador inteligente para dados do Hubble Space Telescope"""
    
    def __init__(self):
        self.supported_instruments = {
            'WFC3/UVIS': {'priority': 10, 'type': 'imaging', 'era': 'modern'},
            'WFC3/IR': {'priority': 9, 'type': 'imaging', 'era': 'modern'},
            'ACS/WFC': {'priority': 8, 'type': 'imaging', 'era': 'modern'},
            'ACS/HRC': {'priority': 7, 'type': 'imaging', 'era': 'modern'},
            'WFPC2': {'priority': 6, 'type': 'imaging', 'era': 'classic'},
            'NICMOS': {'priority': 5, 'type': 'imaging', 'era': 'classic'},
            'FOC': {'priority': 4, 'type': 'imaging', 'era': 'legacy'},
            'WF/PC-1': {'priority': 3, 'type': 'imaging', 'era': 'legacy'}
        }
        
        self.filter_categories = {
            'optical_broad': ['F435W', 'F438W', 'F475W', 'F555W', 'F606W', 'F625W', 'F775W', 'F814W', 'F850LP'],
            'optical_narrow': ['F656N', 'F658N', 'F673N', 'F502N'],
            'infrared': ['F098M', 'F105W', 'F110W', 'F125W', 'F140W', 'F160W'],
            'ultraviolet': ['F218W', 'F255W', 'F275W', 'F336W'],
            'specialty': ['F390W', 'F547M', 'F410M']
        }
        
        self.object_types = {
            'nebula': ['emission', 'reflection', 'planetary', 'supernova_remnant'],
            'galaxy': ['spiral', 'elliptical', 'irregular', 'dwarf'],
            'star': ['variable', 'binary', 'cluster', 'formation_region'],
            'solar_system': ['planet', 'moon', 'asteroid', 'comet']
        }

    def analyze_target_observations(self, target, radius="0.05 deg"):
        """
        Analisa todas as observações disponíveis para um alvo
        
        Args:
            target: Nome do alvo ou coordenadas
            radius: Raio de busca
            
        Returns:
            DataFrame com análise completa das observações
        """
        print(f"🔍 Analisando observações para {target}...")
        
        # Buscar observações
        obs = Observations.query_object(target, radius=radius)
        hst_obs = obs[obs['obs_collection'] == 'HST']
        
        if len(hst_obs) == 0:
            print(f"❌ Nenhuma observação HST encontrada para {target}")
            return None
            
        print(f"✅ Encontradas {len(hst_obs)} observações HST")
        
        # Criar DataFrame para análise
        analysis_data = []
        
        for i, observation in enumerate(hst_obs):
            # Converter row para dict para acesso seguro
            obs_dict = dict(observation)
            
            obs_data = {
                'obs_id': obs_dict.get('obs_id', ''),
                'instrument': obs_dict.get('instrument_name', ''),
                'filters': obs_dict.get('filters', ''),
                'exposure_time': obs_dict.get('t_exptime', 0),
                'proposal_id': obs_dict.get('proposal_id', ''),
                'date_obs': obs_dict.get('t_min', 0),
                'target_name': obs_dict.get('target_name', ''),
                'ra': obs_dict.get('s_ra', 0),
                'dec': obs_dict.get('s_dec', 0)
            }
            
            # Classificar instrumento
            inst_info = self.supported_instruments.get(obs_data['instrument'], {})
            obs_data['instrument_priority'] = inst_info.get('priority', 0)
            obs_data['instrument_era'] = inst_info.get('era', 'unknown')
            
            # Classificar filtros
            obs_data['filter_category'] = self.classify_filters(obs_data['filters'])
            obs_data['rgb_potential'] = self.evaluate_rgb_potential(obs_data['filters'])
            
            # Calcular score de qualidade
            obs_data['quality_score'] = self.calculate_quality_score(obs_data)
            
            analysis_data.append(obs_data)
        
        df = pd.DataFrame(analysis_data)
        return df.sort_values('quality_score', ascending=False)

    def classify_filters(self, filters_str):
        """Classifica os filtros em categorias"""
        if not filters_str:
            return 'unknown'
            
        filters = str(filters_str).split(';') if ';' in str(filters_str) else [str(filters_str)]
        
        categories = []
        for category, filter_list in self.filter_categories.items():
            if any(f in filter_list for f in filters):
                categories.append(category)
        
        return ';'.join(categories) if categories else 'other'

    def evaluate_rgb_potential(self, filters_str):
        """Avalia o potencial para composição RGB"""
        if not filters_str:
            return 0
            
        filters = str(filters_str).split(';') if ';' in str(filters_str) else [str(filters_str)]
        
        # Definir mapeamento RGB ideal
        rgb_filters = {
            'R': ['F814W', 'F775W', 'F850LP', 'F658N', 'F673N'],
            'G': ['F606W', 'F555W', 'F656N', 'F547M'],
            'B': ['F475W', 'F438W', 'F435W', 'F336W', 'F275W']
        }
        
        score = 0
        for channel, channel_filters in rgb_filters.items():
            if any(f in channel_filters for f in filters):
                score += 1
        
        return score  # 0-3, onde 3 é RGB completo

    def calculate_quality_score(self, obs_data):
        """Calcula score de qualidade geral da observação"""
        score = 0
        
        # Prioridade do instrumento (0-10)
        score += obs_data['instrument_priority']
        
        # Potencial RGB (0-6, multiplicado por 2)
        score += obs_data['rgb_potential'] * 2
        
        # Tempo de exposição (normalizado)
        exp_time = obs_data['exposure_time']
        if exp_time > 0:
            score += min(np.log10(exp_time + 1), 3)  # Max 3 pontos
        
        # Bonus para era moderna
        if obs_data['instrument_era'] == 'modern':
            score += 2
        
        return round(score, 2)

    def get_best_observations(self, df, top_n=10, min_rgb_score=2):
        """
        Seleciona as melhores observações baseado nos critérios
        
        Args:
            df: DataFrame com análise das observações
            top_n: Número máximo de observações a retornar
            min_rgb_score: Score mínimo para potencial RGB
            
        Returns:
            DataFrame filtrado com as melhores observações
        """
        if df is None or len(df) == 0:
            return None
        
        # Filtrar por potencial RGB mínimo
        filtered = df[df['rgb_potential'] >= min_rgb_score].copy()
        
        if len(filtered) == 0:
            print("⚠️  Nenhuma observação atende aos critérios RGB mínimos")
            filtered = df.copy()  # Usar todas se nenhuma atender
        
        # Agrupar por instrumento para diversidade
        best_obs = []
        instruments_used = set()
        
        for _, obs in filtered.iterrows():
            if len(best_obs) >= top_n:
                break
                
            # Priorizar diversidade de instrumentos
            if obs['instrument'] not in instruments_used or len(best_obs) < 3:
                best_obs.append(obs)
                instruments_used.add(obs['instrument'])
        
        result_df = pd.DataFrame(best_obs)
        return result_df.head(top_n)

    def create_selection_report(self, target, df_analysis, df_best):
        """Cria relatório detalhado da seleção"""
        
        print(f"\n📊 RELATÓRIO DE SELEÇÃO - {target}")
        print("=" * 60)
        
        if df_analysis is None:
            print("❌ Nenhuma observação encontrada")
            return
        
        # Estatísticas gerais
        print(f"📈 ESTATÍSTICAS GERAIS:")
        print(f"   Total de observações: {len(df_analysis)}")
        print(f"   Instrumentos únicos: {df_analysis['instrument'].nunique()}")
        print(f"   Filtros únicos: {len(set(str(f) for f in df_analysis['filters'].dropna()))}")
        
        # Distribuição por instrumento
        print(f"\n🔬 DISTRIBUIÇÃO POR INSTRUMENTO:")
        inst_counts = df_analysis['instrument'].value_counts()
        for instrument, count in inst_counts.head(5).items():
            priority = self.supported_instruments.get(instrument, {}).get('priority', 0)
            print(f"   {instrument}: {count} obs (prioridade: {priority})")
        
        # Potencial RGB
        print(f"\n🎨 POTENCIAL RGB:")
        rgb_counts = df_analysis['rgb_potential'].value_counts().sort_index(ascending=False)
        for score, count in rgb_counts.items():
            quality = "Excelente" if score == 3 else "Bom" if score == 2 else "Limitado"
            print(f"   Score {score} ({quality}): {count} observações")
        
        # Melhores selecionadas
        if df_best is not None and len(df_best) > 0:
            print(f"\n⭐ MELHORES SELECIONADAS ({len(df_best)}):")
            for i, (_, obs) in enumerate(df_best.iterrows(), 1):
                print(f"   {i}. {obs['instrument']} | Filtros: {obs['filters']} | Score: {obs['quality_score']}")
        
        # Recomendações
        print(f"\n💡 RECOMENDAÇÕES:")
        
        best_instrument = df_analysis.loc[df_analysis['quality_score'].idxmax(), 'instrument']
        print(f"   🥇 Melhor instrumento: {best_instrument}")
        
        best_rgb = df_analysis[df_analysis['rgb_potential'] == df_analysis['rgb_potential'].max()]
        if len(best_rgb) > 0:
            print(f"   🎨 Melhor para RGB: {best_rgb.iloc[0]['instrument']} (score: {best_rgb.iloc[0]['rgb_potential']})")
        
        modern_count = len(df_analysis[df_analysis['instrument_era'] == 'modern'])
        if modern_count > 0:
            print(f"   🚀 Dados modernos disponíveis: {modern_count} observações")

def main():
    """Função principal de demonstração"""
    
    classifier = HubbleDataClassifier()
    
    # Testar com diferentes alvos
    targets = ["M42", "NGC 1300", "M51"]
    
    for target in targets:
        print(f"\n" + "="*80)
        print(f"🎯 ANALISANDO: {target}")
        print("="*80)
        
        # Analisar observações
        df_analysis = classifier.analyze_target_observations(target)
        
        if df_analysis is not None:
            # Selecionar melhores
            df_best = classifier.get_best_observations(df_analysis, top_n=5)
            
            # Criar relatório
            classifier.create_selection_report(target, df_analysis, df_best)
        
        print("\n" + "-"*60)

if __name__ == "__main__":
    main()
