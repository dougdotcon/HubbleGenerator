#!/usr/bin/env python3
"""
Seletor inteligente de dados do Hubble - versão simplificada e robusta
"""

import numpy as np
from astroquery.mast import Observations
from collections import defaultdict, Counter
import json

class SmartHubbleSelector:
    """Seletor inteligente focado em eficiência e robustez"""
    
    def __init__(self):
        # Mapeamento RGB otimizado
        self.rgb_filters = {
            'R': ['F814W', 'F775W', 'F850LP', 'F658N', 'F673N', 'F625W'],
            'G': ['F606W', 'F555W', 'F547M', 'F656N', 'F502N'],
            'B': ['F475W', 'F438W', 'F435W', 'F336W', 'F275W']
        }
        
        self.instrument_priority = {
            'WFC3/UVIS': 10, 'WFC3/IR': 9, 'ACS/WFC': 8, 'ACS/HRC': 7,
            'WFPC2': 6, 'NICMOS': 5, 'FOC': 4
        }
        
        self.preferred_products = ['DRZ', 'DRC', 'FLT', 'FLC']

    def analyze_observations(self, target, radius="0.02 deg"):
        """
        Análise inteligente das observações disponíveis
        
        Args:
            target: Nome do alvo
            radius: Raio de busca
            
        Returns:
            Dict com análise e recomendações
        """
        print(f"🎯 ANÁLISE INTELIGENTE: {target}")
        print("=" * 50)
        
        try:
            # Buscar observações
            obs = Observations.query_object(target, radius=radius)
            hst_obs = obs[obs['obs_collection'] == 'HST']
            
            if len(hst_obs) == 0:
                return {'error': f'Nenhuma observação HST encontrada para {target}'}
            
            print(f"📡 Encontradas {len(hst_obs)} observações HST")
            
            # Analisar observações
            analysis = self.analyze_observation_table(hst_obs)
            
            # Criar recomendações
            recommendations = self.create_smart_recommendations(analysis)
            
            return {
                'target': target,
                'total_observations': len(hst_obs),
                'analysis': analysis,
                'recommendations': recommendations,
                'success': True
            }
            
        except Exception as e:
            return {'error': f'Erro na análise: {str(e)}'}

    def analyze_observation_table(self, obs_table):
        """Analisa a tabela de observações diretamente"""
        
        analysis = {
            'instruments': defaultdict(list),
            'filters': defaultdict(list),
            'rgb_potential': {'R': [], 'G': [], 'B': []},
            'quality_scores': []
        }
        
        print("🔍 Analisando observações...")
        
        for i, obs in enumerate(obs_table):
            try:
                # Extrair dados da observação usando acesso direto por índice
                obs_data = {
                    'obs_id': str(obs['obs_id']),
                    'instrument': str(obs['instrument_name']),
                    'filters': str(obs['filters']),
                    'exposure_time': float(obs['t_exptime']) if obs['t_exptime'] else 0,
                    'target_name': str(obs['target_name']),
                    'proposal_id': str(obs['proposal_id']) if obs['proposal_id'] else '',
                    'obs_date': obs['t_min'] if obs['t_min'] else 0
                }
                
                # Calcular score de qualidade
                quality_score = self.calculate_observation_score(obs_data)
                obs_data['quality_score'] = quality_score
                
                # Classificar por instrumento
                instrument = obs_data['instrument']
                analysis['instruments'][instrument].append(obs_data)
                
                # Classificar por filtro
                filters = obs_data['filters']
                if filters and filters != 'nan':
                    analysis['filters'][filters].append(obs_data)
                    
                    # Classificar para RGB
                    rgb_channel = self.classify_for_rgb_channel(filters)
                    if rgb_channel:
                        analysis['rgb_potential'][rgb_channel].append(obs_data)
                
                analysis['quality_scores'].append(quality_score)
                
            except Exception as e:
                continue  # Pular observações problemáticas
        
        # Ordenar por qualidade
        for channel in analysis['rgb_potential']:
            analysis['rgb_potential'][channel].sort(
                key=lambda x: x['quality_score'], reverse=True
            )
        
        for instrument in analysis['instruments']:
            analysis['instruments'][instrument].sort(
                key=lambda x: x['quality_score'], reverse=True
            )
        
        return analysis

    def classify_for_rgb_channel(self, filters_str):
        """Classifica filtros para canais RGB"""
        if not filters_str or filters_str == 'nan':
            return None
        
        # Verificar cada canal
        for channel, filter_list in self.rgb_filters.items():
            if any(f in filters_str for f in filter_list):
                return channel
        
        return None

    def calculate_observation_score(self, obs_data):
        """Calcula score de qualidade da observação"""
        score = 0
        
        # Score do instrumento
        instrument = obs_data.get('instrument', '')
        score += self.instrument_priority.get(instrument, 0)
        
        # Score do tempo de exposição
        exp_time = obs_data.get('exposure_time', 0)
        if exp_time > 0:
            score += min(np.log10(exp_time + 1), 3)
        
        # Bonus para filtros RGB
        filters = obs_data.get('filters', '')
        if self.classify_for_rgb_channel(filters):
            score += 2
        
        return round(score, 2)

    def create_smart_recommendations(self, analysis):
        """Cria recomendações inteligentes"""
        
        recommendations = []
        
        # Recomendação 1: RGB Completo (se possível)
        rgb_complete = self.find_rgb_complete_set(analysis['rgb_potential'])
        if rgb_complete:
            recommendations.append({
                'type': 'RGB Completo',
                'description': 'Conjunto completo R+G+B para composição RGB ideal',
                'observations': rgb_complete,
                'priority': 1,
                'total_score': sum(obs['quality_score'] for obs in rgb_complete.values())
            })
        
        # Recomendação 2: Melhor instrumento único
        best_instrument = self.find_best_instrument_set(analysis['instruments'])
        if best_instrument:
            recommendations.append({
                'type': f'Melhor Instrumento ({best_instrument["instrument"]})',
                'description': 'Observações do instrumento com maior qualidade média',
                'observations': best_instrument['top_observations'],
                'priority': 2,
                'total_score': best_instrument['avg_score']
            })
        
        # Recomendação 3: Máxima qualidade individual
        top_quality = self.find_top_quality_observations(analysis)
        if top_quality:
            recommendations.append({
                'type': 'Máxima Qualidade',
                'description': 'Observações individuais com maior score de qualidade',
                'observations': top_quality,
                'priority': 3,
                'total_score': sum(obs['quality_score'] for obs in top_quality)
            })
        
        return sorted(recommendations, key=lambda x: x['total_score'], reverse=True)

    def find_rgb_complete_set(self, rgb_potential):
        """Encontra conjunto RGB completo"""
        if not all(rgb_potential[ch] for ch in ['R', 'G', 'B']):
            return None
        
        return {
            'R': rgb_potential['R'][0],
            'G': rgb_potential['G'][0],
            'B': rgb_potential['B'][0]
        }

    def find_best_instrument_set(self, instruments):
        """Encontra o melhor conjunto de um instrumento"""
        best = None
        best_score = 0
        
        for instrument, obs_list in instruments.items():
            if len(obs_list) >= 3:  # Pelo menos 3 observações
                avg_score = np.mean([obs['quality_score'] for obs in obs_list[:5]])
                if avg_score > best_score:
                    best_score = avg_score
                    best = {
                        'instrument': instrument,
                        'top_observations': obs_list[:3],
                        'avg_score': avg_score
                    }
        
        return best

    def find_top_quality_observations(self, analysis):
        """Encontra observações de máxima qualidade"""
        all_obs = []
        
        for instrument_obs in analysis['instruments'].values():
            all_obs.extend(instrument_obs)
        
        # Ordenar por qualidade e pegar top 3
        all_obs.sort(key=lambda x: x['quality_score'], reverse=True)
        
        return all_obs[:3]

    def print_detailed_report(self, result):
        """Imprime relatório detalhado"""
        
        if 'error' in result:
            print(f"❌ {result['error']}")
            return
        
        analysis = result['analysis']
        
        print(f"\n📊 RELATÓRIO DETALHADO - {result['target']}")
        print("=" * 60)
        
        # Estatísticas gerais
        print(f"📈 ESTATÍSTICAS GERAIS:")
        print(f"   Total de observações: {result['total_observations']}")
        print(f"   Instrumentos únicos: {len(analysis['instruments'])}")
        print(f"   Filtros únicos: {len(analysis['filters'])}")
        
        # Top instrumentos
        print(f"\n🔬 TOP INSTRUMENTOS:")
        inst_counts = {k: len(v) for k, v in analysis['instruments'].items()}
        for instrument, count in sorted(inst_counts.items(), key=lambda x: x[1], reverse=True)[:5]:
            priority = self.instrument_priority.get(instrument, 0)
            print(f"   {instrument}: {count} obs (prioridade: {priority})")
        
        # Potencial RGB
        print(f"\n🎨 POTENCIAL RGB:")
        for channel, candidates in analysis['rgb_potential'].items():
            print(f"   Canal {channel}: {len(candidates)} candidatos")
            if candidates:
                best = candidates[0]
                print(f"      Melhor: {best['instrument']} | {best['filters']} | Score: {best['quality_score']}")
        
        # Recomendações
        print(f"\n⭐ RECOMENDAÇÕES:")
        for i, rec in enumerate(result['recommendations'][:3], 1):
            print(f"\n   {i}. {rec['type']} (Score total: {rec['total_score']:.1f})")
            print(f"      {rec['description']}")
            
            if isinstance(rec['observations'], dict):
                # RGB completo
                for channel, obs in rec['observations'].items():
                    print(f"      {channel}: {obs['instrument']} | {obs['filters']} | {obs['quality_score']}")
            elif isinstance(rec['observations'], list):
                # Lista de observações
                for j, obs in enumerate(rec['observations'][:3], 1):
                    print(f"      {j}. {obs['instrument']} | {obs['filters']} | Score: {obs['quality_score']}")

def main():
    """Demonstração do seletor inteligente"""
    
    selector = SmartHubbleSelector()
    
    # Testar com diferentes alvos
    targets = ["M42", "NGC 1300"]
    
    for target in targets:
        result = selector.analyze_observations(target)
        selector.print_detailed_report(result)
        
        if result.get('success'):
            print(f"\n✅ {target}: Análise concluída com sucesso!")
            
            # Mostrar a melhor recomendação
            if result['recommendations']:
                best_rec = result['recommendations'][0]
                print(f"🏆 Melhor estratégia: {best_rec['type']}")
        
        print("\n" + "="*80 + "\n")

if __name__ == "__main__":
    main()
