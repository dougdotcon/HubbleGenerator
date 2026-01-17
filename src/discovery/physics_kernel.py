import numpy as np

class PhysicsKernel:
    """
    Núcleo de Física Unificada e Gravidade Entrópica.
    Implementa as fórmulas fundamentais derivadas no corpus FT-PHY-EG-001.
    """
    
    # Constantes Fundamentais (SI)
    G = 6.67430e-11       # Constante Gravitacional (m^3 kg^-1 s^-2)
    c = 2.99792e8         # Velocidade da luz (m/s)
    H0 = 2.2685e-18       # Constante de Hubble (1/s) ~ 70 km/s/Mpc
    
    # Constantes da Nova Física
    # a0 emergente: a0 = c * H0 (Aceleração de escala cosmológica)
    a0 = c * H0           # ~ 6.8e-10 m/s^2 (Um pouco acima do MOND empirico 1.2e-10, ajustável)
    
    # MOND Empírico (para comparação)
    a0_mond = 1.2e-10
    
    # Escala Fundamental Omega (Adimensional)
    OMEGA = 117.038

    @staticmethod
    def newtonian_force_magnitude(mass_source, r):
        """
        Calcula a força gravitacional Newtoniana clássica por unidade de massa (aceleração).
        g_N = G * M / r^2
        """
        return PhysicsKernel.G * mass_source / (r**2)

    @staticmethod
    def entropic_acceleration(g_newton, a0_scale=None):
        """
        Calcula a aceleração efetiva (observada) sob Gravidade Entrópica.
        Baseado na fórmula de interpolação MONDiana derivada por Verlinde (2016).
        
        g_eff = (g_N + sqrt(g_N^2 + 4 * g_N * a0)) / 2
        
        Args:
            g_newton: Aceleração Newtoniana (m/s^2)
            a0_scale: Escala de aceleração de transição. Se None, usa self.a0_mond.
        
        Returns:
            g_eff: Aceleração Efetiva (m/s^2)
        """
        if a0_scale is None:
            a0_scale = PhysicsKernel.a0_mond
            
        # Fórmula quadrática conservativa para interpolação suave
        # g_eff * (g_eff - a0) = y * g_N ? Não, a formula padrão é g_eff * mu(x) = g_N
        # Usando a forma simples Deep MOND: g_eff = sqrt(g_N * a0) quando g_N << a0
        # E a forma de interpolação simples: g_eff = g_N / (sqrt(1 + (g_N/a0)^-2)) ? NÃO.
        
        # Vamos usar a implementação exata descrita no documento FT-PHY-EG-001:
        # g_obs = (g_N + sqrt(g_N^2 + 4 * g_N * a0)) / 2
        
        term_sqrt = np.sqrt(g_newton**2 + 4 * g_newton * a0_scale)
        g_effective = (g_newton + term_sqrt) / 2
        
        return g_effective

    @staticmethod
    def circular_velocity(g_acc, r):
        """
        Calcula velocidade orbital circular dada uma aceleração central.
        v = sqrt(a * r)
        """
        return np.sqrt(g_acc * r)
    
    @staticmethod
    def toomre_q(kappa, sigma_r, surface_density):
        """
        Calcula o parâmetro de estabilidade de Toomre Q.
        Q = (kappa * sigma_r) / (3.36 * G * Sigma)
        
        Q > 1: Estável
        Q < 1: Instável (Colapso/Barras)
        """
        return (kappa * sigma_r) / (3.36 * PhysicsKernel.G * surface_density)
    
    @staticmethod
    def epicyclic_frequency(r, omega_ang):
        """
        Calcula frequência epicíclica kappa.
        kappa^2 = (2*Omega/r) * d/dr(r^2 * Omega)
        
        Para fins numéricos simples, se v = const (curva plana): kappa = sqrt(2) * v/r
        Se v ~ Kepler (1/sqrt(r)): kappa = v/r
        
        Args:
            r: Raio (array)
            omega_ang: Velocidade angular (v/r) (array)
        """
        # Gradiente numérico do momento angular específico h = r^2 * omega
        h = (r**2) * omega_ang
        dh_dr = np.gradient(h, r)
        
        kappa_sq = (2 * omega_ang / r) * dh_dr
        
        # Proteger contra valores negativos (instabilidade complexa)
        kappa_sq = np.maximum(kappa_sq, 0)
        
        return np.sqrt(kappa_sq)
