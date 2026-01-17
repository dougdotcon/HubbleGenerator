#!/usr/bin/env python3
"""
Teste rápido do Hubble RGB Processor
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from hubble_processor import HubbleProcessor
import time
import traceback

def main():
    print('🔭 Testando processamento Hubble...')
    print('=' * 50)

    try:
        processor = HubbleProcessor()
        print('✅ Processor inicializado')

        print('🎯 Buscando dados para M42 (Nebulosa de Órion)...')
        start_time = time.time()

        # Primeiro teste: apenas busca de observações
        from astroquery.mast import Observations
        obs = Observations.query_object('M42', radius='0.02 deg')
        obs_hst = obs[obs['obs_collection']=='HST']

        print(f'✅ Encontradas {len(obs_hst)} observações HST para M42')

        # Filtrar por instrumentos suportados
        supported_instruments = ['WFC3/UVIS', 'WFC3/IR', 'ACS/WFC', 'WFPC2']
        mask = [str(obs_hst[i]['instrument_name']) in supported_instruments
                for i in range(len(obs_hst))]
        obs_filtered = obs_hst[mask]

        if len(obs_filtered) > 0:
            print(f'✅ {len(obs_filtered)} observações com instrumentos suportados')
            print('   Instrumentos disponíveis:', set(obs_filtered['instrument_name']))

            # Tentar processamento completo
            print('🚀 Iniciando processamento RGB...')
            rgb_path = processor.create_rgb_image('M42')

            elapsed = time.time() - start_time
            print(f'✅ Processamento concluído em {elapsed:.1f}s')
            print(f'📁 Imagem salva em: {rgb_path}')
        else:
            print('⚠️ Nenhuma observação com instrumentos suportados encontrada')
            print('   Tentando processamento mesmo assim...')
            rgb_path = processor.create_rgb_image('M42')
            print(f'📁 Imagem salva em: {rgb_path}')

    except Exception as e:
        print(f'❌ Erro: {e}')
        print('Detalhes do erro:')
        traceback.print_exc()

if __name__ == "__main__":
    main()
