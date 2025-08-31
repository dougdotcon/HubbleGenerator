#!/usr/bin/env python3
"""
Debug das observações do Hubble para entender a estrutura dos dados
"""

from astroquery.mast import Observations

def debug_observations():
    """Debug detalhado das observações"""
    
    print("🔍 DEBUG DAS OBSERVAÇÕES DO HUBBLE")
    print("=" * 50)
    
    # Buscar observações para M42
    target = "M42"
    obs = Observations.query_object(target, radius="0.02 deg")
    hst_obs = obs[obs['obs_collection'] == 'HST']
    
    print(f"📡 Total de observações HST para {target}: {len(hst_obs)}")
    
    if len(hst_obs) > 0:
        # Examinar primeira observação
        first_obs = hst_obs[0]
        
        print(f"\n🔬 ESTRUTURA DA PRIMEIRA OBSERVAÇÃO:")
        print(f"   Tipo: {type(first_obs)}")
        
        # Tentar diferentes formas de acessar os dados
        print(f"\n📋 COLUNAS DISPONÍVEIS:")
        if hasattr(hst_obs, 'colnames'):
            for i, col in enumerate(hst_obs.colnames[:20]):  # Primeiras 20 colunas
                try:
                    value = first_obs[col]
                    print(f"   {i+1:2d}. {col:20s}: {str(value)[:50]}")
                except:
                    print(f"   {i+1:2d}. {col:20s}: <erro ao acessar>")
        
        # Procurar colunas específicas que nos interessam
        print(f"\n🎯 COLUNAS DE INTERESSE:")
        interest_cols = [
            'obs_id', 'instrument_name', 'filters', 't_exptime', 
            'target_name', 'proposal_id', 's_ra', 's_dec'
        ]
        
        for col in interest_cols:
            if col in hst_obs.colnames:
                try:
                    value = first_obs[col]
                    print(f"   ✅ {col:15s}: {value}")
                except:
                    print(f"   ❌ {col:15s}: <erro>")
            else:
                print(f"   ⚠️  {col:15s}: <não encontrada>")
        
        # Mostrar algumas observações com filtros
        print(f"\n🎨 AMOSTRAS COM FILTROS:")
        count = 0
        for i, obs in enumerate(hst_obs):
            if count >= 10:
                break
                
            try:
                filters = obs['filters'] if 'filters' in hst_obs.colnames else 'N/A'
                instrument = obs['instrument_name'] if 'instrument_name' in hst_obs.colnames else 'N/A'
                
                if filters and str(filters) != 'nan' and str(filters) != '':
                    count += 1
                    print(f"   {count}. {instrument:12s} | {filters}")
                    
            except:
                continue
        
        # Estatísticas de instrumentos
        if 'instrument_name' in hst_obs.colnames:
            print(f"\n🔬 INSTRUMENTOS ENCONTRADOS:")
            instruments = {}
            for obs in hst_obs:
                try:
                    inst = str(obs['instrument_name'])
                    instruments[inst] = instruments.get(inst, 0) + 1
                except:
                    continue
            
            for inst, count in sorted(instruments.items(), key=lambda x: x[1], reverse=True)[:10]:
                print(f"   {inst:15s}: {count:4d} observações")
        
        # Estatísticas de filtros
        if 'filters' in hst_obs.colnames:
            print(f"\n🎨 FILTROS ENCONTRADOS:")
            filters = {}
            for obs in hst_obs:
                try:
                    filt = str(obs['filters'])
                    if filt and filt != 'nan' and filt != '':
                        filters[filt] = filters.get(filt, 0) + 1
                except:
                    continue
            
            for filt, count in sorted(filters.items(), key=lambda x: x[1], reverse=True)[:15]:
                print(f"   {filt:15s}: {count:4d} observações")

def test_simple_access():
    """Teste de acesso simples aos dados"""
    
    print(f"\n🧪 TESTE DE ACESSO SIMPLES")
    print("=" * 40)
    
    target = "M42"
    obs = Observations.query_object(target, radius="0.01 deg")  # Raio menor
    hst_obs = obs[obs['obs_collection'] == 'HST']
    
    print(f"📡 Observações encontradas: {len(hst_obs)}")
    
    # Tentar processar algumas observações
    processed = 0
    rgb_candidates = {'R': [], 'G': [], 'B': []}
    
    rgb_filters = {
        'R': ['F814W', 'F775W', 'F850LP', 'F658N', 'F673N'],
        'G': ['F606W', 'F555W', 'F547M', 'F656N', 'F502N'],
        'B': ['F475W', 'F438W', 'F435W', 'F336W', 'F275W']
    }
    
    for i, obs in enumerate(hst_obs[:100]):  # Processar apenas primeiras 100
        try:
            # Tentar extrair dados essenciais
            obs_data = {}
            
            # Método mais robusto de acesso
            for col in hst_obs.colnames:
                try:
                    obs_data[col] = obs[col]
                except:
                    obs_data[col] = None
            
            # Verificar se tem os dados essenciais
            if obs_data.get('instrument_name') and obs_data.get('filters'):
                instrument = str(obs_data['instrument_name'])
                filters = str(obs_data['filters'])
                
                # Classificar para RGB
                for channel, filter_list in rgb_filters.items():
                    if any(f in filters for f in filter_list):
                        rgb_candidates[channel].append({
                            'instrument': instrument,
                            'filters': filters,
                            'obs_id': str(obs_data.get('obs_id', ''))
                        })
                        break
                
                processed += 1
                
        except Exception as e:
            continue
    
    print(f"✅ Processadas com sucesso: {processed} observações")
    print(f"\n🎨 CANDIDATOS RGB ENCONTRADOS:")
    for channel, candidates in rgb_candidates.items():
        print(f"   Canal {channel}: {len(candidates)} candidatos")
        for i, candidate in enumerate(candidates[:3]):  # Mostrar top 3
            print(f"      {i+1}. {candidate['instrument']} | {candidate['filters']}")

def main():
    """Função principal de debug"""
    
    try:
        debug_observations()
        test_simple_access()
        
        print(f"\n✅ DEBUG CONCLUÍDO")
        print("💡 Use essas informações para corrigir o seletor")
        
    except Exception as e:
        print(f"❌ Erro no debug: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
