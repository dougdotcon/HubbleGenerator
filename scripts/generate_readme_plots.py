import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from skimage.draw import disk

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from discovery.omega_analyzer import OmegaHarmonicAnalyzer

def generate_omega_plot():
    print("Generating Omega Scan Plot...")
    
    # Create a synthetic image with clusters positioned at Omega-harmonic distances
    img = np.zeros((500, 500))
    
    # Omega = 117.038
    # Base distance
    p0 = (250, 250)
    
    # Create clusters
    blobs = []
    
    # Center blob
    rr, cc = disk(p0, 10, shape=img.shape)
    img[rr, cc] = 1.0
    blobs.append((p0[0], p0[1], 10))
    
    # Blob at distance linear
    d1 = 50
    p1 = (250, 250 + d1)
    rr, cc = disk(p1, 8, shape=img.shape)
    img[rr, cc] = 0.8
    blobs.append((p1[0], p1[1], 8))
    
    # Blob at distance d1 * sqrt(Omega) ~ 50 * 10.8 = 540 (Too far)
    # Let's use smaller scale or Omega^(1/3) ~ 4.89
    # d2 = 50 * 4.89 = 244.5
    d2 = int(d1 * 4.89)
    p2 = (250, 250 - d2) # Left
    if 0 <= p2[1] < 500:
        rr, cc = disk(p2, 12, shape=img.shape)
        img[rr, cc] = 0.9
        blobs.append((p2[0], p2[1], 12))
        
    # Analyze
    analyzer = OmegaHarmonicAnalyzer()
    # Mocking detection since we built the image
    detected_blobs = np.array(blobs) 
    
    results = analyzer.analyze_spatial_harmonics(detected_blobs)
    
    # Plot
    fig, ax = plt.subplots(figsize=(10, 6), facecolor='white')
    ax.imshow(img, cmap='magma', origin='lower')
    
    # Annotation
    ax.set_title(f"Omega Harmonic Scan: Resonance Score {results.get('resonance_score', 0)}/3.0", fontsize=14)
    ax.axis('off')
    
    output_file = "omega_scan_demo.png"
    plt.savefig(output_file, bbox_inches='tight', dpi=150)
    print(f"Saved {output_file}")

if __name__ == "__main__":
    generate_omega_plot()
