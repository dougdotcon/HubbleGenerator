import sys
from pathlib import Path
import numpy as np
import os

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from app import HubbleRGBApp

def test_interface_methods():
    print("\n🔬 TESTE: Interface de Descoberta")
    print("=" * 60)
    
    app = HubbleRGBApp()
    
    # 1. Testar Stability Audit
    print("Testando Estabilidade...")
    # Criar imagem dummy (gradiente radial)
    y, x = np.ogrid[:100, :100]
    center = (50, 50)
    dist_from_center = np.sqrt((x - center[0])**2 + (y-center[1])**2)
    dummy_img = 255 * np.exp(-dist_from_center/20)
    dummy_img = np.dstack([dummy_img, dummy_img, dummy_img]).astype(np.uint8)
    
    path, msg = app.run_stability_audit(dummy_img, 7000, 0.05)
    
    print(f"Path: {path}")
    print(f"Msg: {msg[:100]}...") # Print first 100 chars
    
    if path and os.path.exists(path) and "RELATÓRIO" in msg:
        print("✅ Stability Audit: PASS")
    else:
        print("❌ Stability Audit: FAIL")
        
    # 2. Testar Omega Scanner
    print("\nTestando Omega Scanner...")
    # Criar imagem com blobs
    dummy_blobs = np.zeros((100, 100))
    # Adicionar alguns pontos brilhantes
    dummy_blobs[20, 20] = 255
    dummy_blobs[50, 50] = 255
    dummy_blobs[80, 80] = 255
    dummy_blobs = np.dstack([dummy_blobs, dummy_blobs, dummy_blobs]).astype(np.uint8)
    
    path, msg = app.run_omega_scanner(dummy_blobs)
    
    print(f"Path: {path}")
    print(f"Msg: {msg[:100]}...")
    
    if path and os.path.exists(path) and "ESCANEAMENTO" in msg:
        print("✅ Omega Scanner: PASS")
    else:
        print("❌ Omega Scanner: FAIL")

if __name__ == "__main__":
    test_interface_methods()
