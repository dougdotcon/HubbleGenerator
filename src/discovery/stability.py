import numpy as np
from .physics_kernel import PhysicsKernel

class GalacticStabilityAuditor:
    """
    Auditor de Estabilidade Galáctica.
    Analisa se uma galáxia deveria ser estável ou instável segundo diferentes modelos físicos.
    """
    
    def __init__(self, mass_to_light_ratio=0.5):
        """
        Args:
            mass_to_light_ratio (float): Relação Massa/Luminosidade solar (M_sun/L_sun).
                                         0.5 é típico para discos estelares jovens/azuis.
        """
        self.ml_ratio = mass_to_light_ratio
        
    def analyze_stability(self, radii_kpc, luminosity_profile_Lsun_pc2):
        """
        Realiza análise completa de estabilidade (Toomre Q) para os modelos Newtoniano e Entrópico.
        
        Args:
            radii_kpc (array): Raios em kiloparsecs
            luminosity_profile_Lsun_pc2 (array): Densidade superficial de luminosidade (L_sun/pc^2)
            
        Returns:
            dict: Resultados contendo curvas Q_newton, Q_entropic e metadados.
        """
        # 1. Converter Unidades
        r_meters = radii_kpc * 3.086e19  # kpc -> metros
        
        # Converter L_sun/pc^2 -> kg/m^2
        # 1 L_sun ~ não importa, usamos ML ratio direto
        # Sigma (kg/m^2) = (L_sun/pc^2) * (M_sun/L_sun) * (kg/M_sun) / (m/pc)^2
        
        M_sun_kg = 1.989e30
        pc_meters = 3.086e16
        
        # Sigma em kg/m^2
        sigma_mass = luminosity_profile_Lsun_pc2 * self.ml_ratio * (M_sun_kg / pc_meters**2)
        
        # 2. Calcular Massa Envolta M(<r)
        # Integral cumulativa: M(R) = Integral(2*pi*r*Sigma(r) dr)
        m_enclosed = np.zeros_like(r_meters)
        dr = np.gradient(r_meters)
        integrand = 2 * np.pi * r_meters * sigma_mass
        m_enclosed = np.cumsum(integrand * dr)
        
        # 3. Calcular Acelerações
        # Aceleração Newtoniana (apenas massa bariônica visível)
        acc_newton = np.zeros_like(r_meters)
        mask = r_meters > 0
        acc_newton[mask] = PhysicsKernel.newtonian_force_magnitude(m_enclosed[mask], r_meters[mask])
        
        # Aceleração Entrópica (Corrige Newton)
        acc_entropic = PhysicsKernel.entropic_acceleration(acc_newton)
        
        # 4. Calcular Velocidades Orbitais
        v_newton = PhysicsKernel.circular_velocity(acc_newton, r_meters)
        v_entropic = PhysicsKernel.circular_velocity(acc_entropic, r_meters)
        
        # 5. Calcular Frequências Epicíclicas (Kappa)
        # Omega = v/r
        omega_newton = np.zeros_like(v_newton)
        omega_entropic = np.zeros_like(v_entropic)
        
        omega_newton[mask] = v_newton[mask] / r_meters[mask]
        omega_entropic[mask] = v_entropic[mask] / r_meters[mask]
        
        kappa_newton = PhysicsKernel.epicyclic_frequency(r_meters, omega_newton)
        kappa_entropic = PhysicsKernel.epicyclic_frequency(r_meters, omega_entropic)
        
        # 6. Calcular Dispersão de Velocidade Radial (Sigma_R)
        # Assumimos disco frio, Sigma_R ~ 20% da velocidade orbital local
        # Isso é uma simplificação; dados reais precisariam de espectroscopia.
        sigma_r_vel_newton = 0.2 * v_newton
        sigma_r_vel_entropic = 0.2 * v_entropic
        
        # 7. Calcular Critério de Toomre Q
        # Q = (kappa * sigma_v) / (3.36 * G * Sigma_mass)
        # Evitar divisão por zero onde Sigma é muito baixo (borda externa)
        safe_sigma = sigma_mass.copy()
        safe_sigma[safe_sigma < 1e-10] = 1e-10
        
        q_newton = (kappa_newton * sigma_r_vel_newton) / (3.36 * PhysicsKernel.G * safe_sigma)
        q_entropic = (kappa_entropic * sigma_r_vel_entropic) / (3.36 * PhysicsKernel.G * safe_sigma)
        
        return {
            "radii_kpc": radii_kpc,
            "velocity_newton": v_newton / 1000, # km/s
            "velocity_entropic": v_entropic / 1000, # km/s
            "q_newton": q_newton,
            "q_entropic": q_entropic,
            "sigma_mass": sigma_mass
        }

    def generate_synthetic_profile(self, r_kpc, i0, h_length):
        """
        Gera um perfil de luminosidade exponencial sintético (Freeman disk).
        I(r) = I0 * exp(-r/h)
        Útil para testes sem baixar dados reais.
        """
        return i0 * np.exp(-r_kpc / h_length)
