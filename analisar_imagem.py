#!/usr/bin/env python3
"""
Análise detalhada da imagem M42 RGB gerada
"""

from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
import os

def analisar_imagem_rgb(img_path):
    """Análise completa da imagem RGB"""
    
    if not os.path.exists(img_path):
        print(f"❌ Arquivo não encontrado: {img_path}")
        return
    
    print('🔍 ANÁLISE DETALHADA DA IMAGEM M42')
    print('=' * 50)
    
    # Carregar imagem
    img = Image.open(img_path)
    img_array = np.array(img)
    
    # Informações básicas
    print(f'📁 Arquivo: {img_path}')
    print(f'📏 Dimensões: {img.size} pixels')
    print(f'🎨 Canais: {img_array.shape}')
    print(f'📊 Tipo: {img_array.dtype}')
    print(f'🌈 Modo: {img.mode}')
    print(f'📦 Tamanho: {os.path.getsize(img_path) / 1024 / 1024:.1f} MB')
    
    # Análise dos canais RGB
    if len(img_array.shape) >= 3 and img_array.shape[2] >= 3:
        r_channel = img_array[:,:,0]
        g_channel = img_array[:,:,1] 
        b_channel = img_array[:,:,2]
        
        print(f'\n📈 ESTATÍSTICAS DOS CANAIS:')
        channels = [(r_channel, 'Vermelho 🔴'), (g_channel, 'Verde 🟢'), (b_channel, 'Azul 🔵')]
        
        for channel, name in channels:
            mean_val = np.mean(channel)
            std_val = np.std(channel)
            min_val = np.min(channel)
            max_val = np.max(channel)
            median_val = np.median(channel)
            
            print(f'  {name:12}: μ={mean_val:6.1f} σ={std_val:6.1f} med={median_val:6.1f} [{min_val:3d}-{max_val:3d}]')
        
        # Análise de qualidade
        rgb_data = img_array[:,:,:3]
        overall_mean = np.mean(rgb_data)
        overall_std = np.std(rgb_data)
        
        print(f'\n🎯 QUALIDADE DA IMAGEM:')
        print(f'  Brilho médio: {overall_mean:.1f}/255 ({overall_mean/255*100:.1f}%)')
        print(f'  Contraste (σ): {overall_std:.1f}')
        
        # Análise de saturação e clipping
        saturated_pixels = np.sum(rgb_data >= 250)
        total_pixels = rgb_data.size
        saturation_pct = (saturated_pixels / total_pixels) * 100
        
        dark_pixels = np.sum(rgb_data <= 5)
        dark_pct = (dark_pixels / total_pixels) * 100
        
        mid_range = np.sum((rgb_data > 50) & (rgb_data < 200))
        mid_pct = (mid_range / total_pixels) * 100
        
        print(f'  Pixels saturados (≥250): {saturation_pct:.2f}%')
        print(f'  Pixels muito escuros (≤5): {dark_pct:.2f}%') 
        print(f'  Pixels em faixa média: {mid_pct:.1f}%')
        
        # Análise de histograma
        print(f'\n📊 DISTRIBUIÇÃO DE INTENSIDADES:')
        for channel, name, color in [(r_channel, 'R', '🔴'), (g_channel, 'G', '🟢'), (b_channel, 'B', '🔵')]:
            hist, _ = np.histogram(channel, bins=10, range=(0, 255))
            hist_pct = hist / np.sum(hist) * 100
            dominant_range = np.argmax(hist_pct)
            print(f'  Canal {color}: Pico na faixa {dominant_range*25.5:.0f}-{(dominant_range+1)*25.5:.0f} ({hist_pct[dominant_range]:.1f}%)')

def sugerir_melhorias():
    """Sugere melhorias baseadas na análise"""
    
    print(f'\n🚀 SUGESTÕES DE MELHORIA DO SISTEMA:')
    print('=' * 50)
    
    print('1. 🎨 PROCESSAMENTO DE IMAGEM:')
    print('   • Implementar múltiplos tipos de stretch (Linear, Log, Sqrt)')
    print('   • Adicionar ajuste de gamma personalizado')
    print('   • Implementar equalização de histograma adaptativa')
    print('   • Adicionar filtros de redução de ruído')
    
    print('\n2. 🔧 COMPOSIÇÃO RGB:')
    print('   • Permitir ajuste individual de canais (R, G, B)')
    print('   • Implementar balanço de branco automático')
    print('   • Adicionar opções de saturação e matiz')
    print('   • Suporte a paletas de cor personalizadas')
    
    print('\n3. 🖥️ INTERFACE DO USUÁRIO:')
    print('   • Sliders interativos para stretch parameters')
    print('   • Preview em tempo real das alterações')
    print('   • Comparação lado-a-lado (antes/depois)')
    print('   • Salvar configurações como presets')
    
    print('\n4. 📊 ANÁLISE E FEEDBACK:')
    print('   • Histogramas em tempo real por canal')
    print('   • Métricas de qualidade da imagem')
    print('   • Detecção automática de over/under exposure')
    print('   • Sugestões automáticas de parâmetros')
    
    print('\n5. 🤖 INTEGRAÇÃO IA:')
    print('   • Prompts específicos por tipo de objeto')
    print('   • Enhancement automático baseado no alvo')
    print('   • Comparação com imagens de referência')
    print('   • Geração de múltiplas variações')

def main():
    """Função principal"""
    img_path = 'hst_downloads/M42_rgb.png'
    
    analisar_imagem_rgb(img_path)
    sugerir_melhorias()
    
    print(f'\n✨ PRÓXIMOS PASSOS RECOMENDADOS:')
    print('1. Testar enhancement com IA no Gradio')
    print('2. Experimentar diferentes alvos (NGC 1300, M51)')
    print('3. Implementar melhorias sugeridas')
    print('4. Comparar com imagens oficiais do Hubble')

if __name__ == "__main__":
    main()
