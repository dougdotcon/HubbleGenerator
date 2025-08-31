#!/usr/bin/env python3
"""
Conversor de imagens para proporção 16:9 com remoção de bordas cinzas
"""

from PIL import Image, ImageOps
import numpy as np
import os

def detectar_bordas_cinzas(img_array, threshold=80):
    """Detecta bordas cinzas/escuras na imagem"""
    h, w = img_array.shape[:2]
    
    # Verificar bordas
    bordas = {
        'top': 0,
        'bottom': 0,
        'left': 0,
        'right': 0
    }
    
    # Detectar borda superior
    for i in range(min(h//4, 50)):  # Verificar até 1/4 da altura ou 50px
        row_mean = np.mean(img_array[i, :, :3]) if len(img_array.shape) > 2 else np.mean(img_array[i, :])
        if row_mean < threshold:
            bordas['top'] = i + 1
        else:
            break
    
    # Detectar borda inferior
    for i in range(min(h//4, 50)):
        row_mean = np.mean(img_array[h-1-i, :, :3]) if len(img_array.shape) > 2 else np.mean(img_array[h-1-i, :])
        if row_mean < threshold:
            bordas['bottom'] = i + 1
        else:
            break
    
    # Detectar borda esquerda
    for i in range(min(w//4, 50)):
        col_mean = np.mean(img_array[:, i, :3]) if len(img_array.shape) > 2 else np.mean(img_array[:, i])
        if col_mean < threshold:
            bordas['left'] = i + 1
        else:
            break
    
    # Detectar borda direita
    for i in range(min(w//4, 50)):
        col_mean = np.mean(img_array[:, w-1-i, :3]) if len(img_array.shape) > 2 else np.mean(img_array[:, w-1-i])
        if col_mean < threshold:
            bordas['right'] = i + 1
        else:
            break
    
    return bordas

def crop_to_content(img):
    """Remove bordas cinzas/escuras da imagem"""
    img_array = np.array(img)
    bordas = detectar_bordas_cinzas(img_array)
    
    h, w = img_array.shape[:2]
    
    # Calcular área de crop
    left = bordas['left']
    top = bordas['top']
    right = w - bordas['right']
    bottom = h - bordas['bottom']
    
    print(f"🔍 Bordas detectadas: top={bordas['top']}, bottom={bordas['bottom']}, left={bordas['left']}, right={bordas['right']}")
    
    # Crop a imagem
    if left < right and top < bottom:
        cropped = img.crop((left, top, right, bottom))
        print(f"✂️  Crop aplicado: {img.size} → {cropped.size}")
        return cropped
    else:
        print("⚠️  Nenhum crop necessário")
        return img

def convert_to_16_9(img, target_width=1920):
    """Converte imagem para proporção 16:9"""
    
    # Calcular dimensões 16:9
    target_height = int(target_width * 9 / 16)
    target_ratio = 16 / 9
    
    # Obter dimensões atuais
    current_width, current_height = img.size
    current_ratio = current_width / current_height
    
    print(f"📐 Proporção atual: {current_ratio:.2f}:1")
    print(f"📐 Proporção desejada: {target_ratio:.2f}:1 (16:9)")
    
    if abs(current_ratio - target_ratio) < 0.01:
        # Já está em 16:9, apenas redimensionar
        result = img.resize((target_width, target_height), Image.Resampling.LANCZOS)
        print("✅ Imagem já em 16:9, apenas redimensionada")
    elif current_ratio > target_ratio:
        # Imagem muito larga, crop horizontal
        new_width = int(current_height * target_ratio)
        left = (current_width - new_width) // 2
        cropped = img.crop((left, 0, left + new_width, current_height))
        result = cropped.resize((target_width, target_height), Image.Resampling.LANCZOS)
        print(f"📏 Crop horizontal aplicado: {current_width}x{current_height} → {new_width}x{current_height}")
    else:
        # Imagem muito alta, crop vertical
        new_height = int(current_width / target_ratio)
        top = (current_height - new_height) // 2
        cropped = img.crop((0, top, current_width, top + new_height))
        result = cropped.resize((target_width, target_height), Image.Resampling.LANCZOS)
        print(f"📏 Crop vertical aplicado: {current_width}x{current_height} → {current_width}x{new_height}")
    
    return result

def processar_imagem_16_9(input_path, output_path=None, target_width=1920, force_16_9=True):
    """Pipeline completo para converter imagem para 16:9 (padrão do sistema)"""
    
    if not os.path.exists(input_path):
        print(f"❌ Arquivo não encontrado: {input_path}")
        return None
    
    if output_path is None:
        name, ext = os.path.splitext(input_path)
        output_path = f"{name}_16x9{ext}"
    
    print(f"🖼️  PROCESSANDO: {input_path}")
    print("=" * 60)
    
    # Carregar imagem
    img = Image.open(input_path)
    print(f"📁 Original: {img.size} ({img.mode})")
    
    # 1. Remover bordas cinzas
    img_cropped = crop_to_content(img)
    
    # 2. Converter para 16:9
    img_16_9 = convert_to_16_9(img_cropped, target_width)
    
    # 3. Salvar resultado
    img_16_9.save(output_path, quality=95, optimize=True)
    
    # Informações finais
    original_size = os.path.getsize(input_path) / 1024 / 1024
    final_size = os.path.getsize(output_path) / 1024 / 1024
    
    print(f"✅ RESULTADO FINAL:")
    print(f"   📁 Arquivo: {output_path}")
    print(f"   📏 Dimensões: {img_16_9.size}")
    print(f"   📊 Proporção: {img_16_9.size[0]/img_16_9.size[1]:.2f}:1")
    print(f"   💾 Tamanho: {original_size:.1f}MB → {final_size:.1f}MB")
    
    return output_path

def main():
    """Função principal"""
    
    # Processar imagem enhanced
    input_path = "hst_downloads/M42_enhanced.png"
    
    if os.path.exists(input_path):
        print("🎬 CONVERTENDO PARA 16:9 - QUALIDADE CINEMA")
        print("=" * 60)
        
        # Versão Full HD
        output_1080p = processar_imagem_16_9(
            input_path, 
            "hst_downloads/M42_enhanced_16x9_1080p.png",
            target_width=1920
        )
        
        print("\n" + "=" * 60)
        
        # Versão 4K
        output_4k = processar_imagem_16_9(
            input_path,
            "hst_downloads/M42_enhanced_16x9_4K.png", 
            target_width=3840
        )
        
        print(f"\n🎉 CONVERSÃO COMPLETA!")
        print(f"✅ Full HD: {output_1080p}")
        print(f"✅ 4K: {output_4k}")
        
    else:
        print(f"❌ Arquivo não encontrado: {input_path}")
        print("Execute primeiro: python teste_enhancement.py")

if __name__ == "__main__":
    main()
