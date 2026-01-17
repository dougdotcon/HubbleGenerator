import numpy as np
from scipy import ndimage

def get_radial_profile(image, center=None, max_radius=None, bins=100):
    """
    Calcula o perfil radial médio de uma imagem 2D.
    
    Args:
        image (2D array): Imagem de entrada.
        center (tuple): Coordenadas (y, x) do centro. Se None, usa o centro geométrico.
        max_radius (float): Raio máximo. Se None, usa a menor dimensão.
        bins (int): Número de anéis para calcular a média.
        
    Returns:
        radii (array): Raios em pixels.
        profile (array): Intensidade média em cada raio.
    """
    y, x = np.indices((image.shape))
    
    if center is None:
        center = np.array([(image.shape[0]-1)/2.0, (image.shape[1]-1)/2.0])
        
    r = np.sqrt((x - center[1])**2 + (y - center[0])**2)
    
    if max_radius is None:
        max_radius = min(image.shape) / 2.0
    
    # Criar bins radiais
    bin_edges = np.linspace(0, max_radius, bins+1)
    
    # Calcular média em cada anel
    # Uma forma rápida é usar histogramas ponderados
    
    # Soma das intensidades em cada bin
    total_intensity, _ = np.histogram(r, bins=bin_edges, weights=image)
    
    # Contagem de pixels em cada bin
    pixel_counts, _ = np.histogram(r, bins=bin_edges)
    
    # Evitar divisão por zero
    pixel_counts[pixel_counts == 0] = 1
    
    profile = total_intensity / pixel_counts
    
    # Raios médios de cada bin
    radii = (bin_edges[:-1] + bin_edges[1:]) / 2.0
    
    return radii, profile
