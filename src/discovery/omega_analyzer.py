import numpy as np
from scipy.spatial.distance import pdist
from skimage.feature import blob_log
from .physics_kernel import PhysicsKernel

class OmegaHarmonicAnalyzer:
    """
    Analisador de Harmônicos Omega.
    Busca assinaturas da escala fundamental Omega (117.038) na distribuição espacial de objetos.
    """
    
    def __init__(self):
        self.omega = PhysicsKernel.OMEGA
        
    def detect_clusters(self, image_data, min_sigma=1, max_sigma=30, num_sigma=10, threshold=0.1):
        """
        Detecta aglomerados (blobs) na imagem usando Laplacian of Gaussian (LoG).
        
        Args:
            image_data (2D array): Imagem normalizada
            
        Returns:
            blobs: Array com (y, x, sigma) dos blobs detectados
        """
        # Normalizar se necessário não for float
        if image_data.dtype != np.float64:
             image_data = image_data.astype(float) / image_data.max()
             
        blobs = blob_log(image_data, min_sigma=min_sigma, max_sigma=max_sigma, num_sigma=num_sigma, threshold=threshold)
        return blobs
    
    def analyze_spatial_harmonics(self, blobs):
        """
        Analisa a distribuição de distâncias entre os blobs.
        
        Returns:
            dict: Métricas de ressonância Omega.
        """
        if len(blobs) < 2:
            return {"error": "Insuficient blobs"}
            
        coords = blobs[:, 0:2] # y, x
        
        # Calcular todas as distâncias par-a-par
        distances = pdist(coords)
        
        # Histograma de distâncias
        hist, bin_edges = np.histogram(distances, bins=50)
        bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2
        
        # Encontrar picos significativos no histograma
        # Simplificação: pegamos os 3 maiores picos
        peak_indices = np.argsort(hist)[-3:]
        peak_distances = bin_centers[peak_indices]
        
        # Verificar ressonância Omega
        # Hipótese: D1 / D2 ~ Omega ou D ~ Base * Omega^n
        
        resonance_score = 0
        matches = []
        
        # Teste 1: Razão entre picos
        if len(peak_distances) >= 2:
            sorted_peaks = np.sort(peak_distances)
            ratio = sorted_peaks[-1] / sorted_peaks[0]
            
            # Quão perto está de raiz ou potência de Omega?
            # Omega^(1/3) ~ 4.89
            # Omega^(1/2) ~ 10.81
            target_ratios = [np.sqrt(self.omega), np.cbrt(self.omega), self.omega]
            
            for target in target_ratios:
                if np.isclose(ratio, target, rtol=0.1): # 10% tolerância
                    resonance_score += 1.0
                    matches.append(f"Ratio {ratio:.2f} ~ {target:.2f}")

        return {
            "blob_count": len(blobs),
            "peak_distances": peak_distances,
            "resonance_score": resonance_score,
            "matches": matches
        }
