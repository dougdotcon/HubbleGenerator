import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

# Adicionar src ao path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from discovery.physics_kernel import PhysicsKernel
from discovery.stability import GalacticStabilityAuditor

def test_physics_core():
    print("\n🔬 TESTE 1: Núcleo de Física (Verificação Matemática)")
    print("=" * 60)
    
    # 1. Testar Gravidade Newtoniana (Terra-Sol)
    M_sun = 1.989e30
    dist_earth = 1.496e11
    acc_expected = PhysicsKernel.G * M_sun / dist_earth**2 # ~0.00593 m/s^2
    acc_calc = PhysicsKernel.newtonian_force_magnitude(M_sun, dist_earth)
    
    print(f"Aceleração Terra-Sol (Newton):")
    print(f"  Analítico: {acc_expected:.6e} m/s^2")
    print(f"  Kernel:    {acc_calc:.6e} m/s^2")
    
    if np.isclose(acc_expected, acc_calc):
        print("  ✅ Validação Newtoniana: PASS")
    else:
        print("  ❌ Validação Newtoniana: FAIL")

    # 2. Testar Correção Entrópica (Regime MOND profundo)
    # No regime a_N << a0, a_eff ~ sqrt(a_N * a0)
    a_newton_weak = 1e-12 # Muito fraca
    a0 = PhysicsKernel.a0
    a_eff_calc = PhysicsKernel.entropic_acceleration(a_newton_weak, a0_scale=a0)
    a_eff_approx = np.sqrt(a_newton_weak * a0)
    
    print(f"\nRegime Entrópico Profundo (a_N = 1e-12):")
    print(f"  Newton:   {a_newton_weak:.2e}")
    print(f"  Verlinde: {a_eff_calc:.2e}")
    print(f"  Aprox:    {a_eff_approx:.2e}")
    print(f"  Boost:    {a_eff_calc/a_newton_weak:.1f}x")
    
    if np.isclose(a_eff_calc, a_eff_approx, rtol=0.1): # 10% tolerância na transição
        print("  ✅ Validação Entrópica: PASS")
    else:
        print("  ❌ Validação Entrópica: FAIL")

def test_stability_auditor():
    print("\n🌌 TESTE 2: Auditor de Estabilidade (Disco Sintético)")
    print("=" * 60)
    
    auditor = GalacticStabilityAuditor(mass_to_light_ratio=0.5)
    
    # Criar galáxia sintética (Disco Exponencial de Freeman)
    # Levemente instável para Newton, mas estável para Verlinde
    r_kpc = np.linspace(0.1, 30, 100)
    
    # Parâmetros ajustados para criar o cenário de teste
    # Luminosidade central alta, decaimento rápido
    luminosity = auditor.generate_synthetic_profile(r_kpc, i0=500, h_length=3.0)
    
    results = auditor.analyze_stability(r_kpc, luminosity)
    
    q_n = results['q_newton']
    q_e = results['q_entropic']
    
    print(f"Raio (kpc) | V_Newton | V_Verlinde | Q_Newton | Q_Verlinde")
    print("-" * 65)
    
    # Amostrar alguns pontos
    indices = [10, 30, 50, 80, 95]
    for i in indices:
        r = r_kpc[i]
        vn = results['velocity_newton'][i]
        ve = results['velocity_entropic'][i]
        qn = q_n[i]
        qe = q_e[i]
        
        status = ""
        if qn < 1 and qe > 1:
            status = "✨ ANOMALIA (Salvo por Verlinde)"
        elif qn < 1 and qe < 1:
            status = "💀 Instável"
        elif qn > 1 and qe > 1:
            status = "🔵 Estável (Ambos)"
            
        print(f"{r:5.1f}      | {vn:6.1f}   | {ve:6.1f}     | {qn:5.2f}    | {qe:5.2f}     {status}")

    # Plotar
    try:
        plt.figure(figsize=(10, 6))
        plt.plot(r_kpc, q_n, 'r--', label='Newton (Q < 1 Colapso)')
        plt.plot(r_kpc, q_e, 'g-', label='Entrópico (Verlinde)')
        plt.axhline(1.0, color='k', linestyle=':', label='Limiar de Estabilidade')
        plt.title('Auditoria de Estabilidade: Newton vs Verlinde')
        plt.xlabel('Raio (kpc)')
        plt.ylabel('Toomre Q Parameter')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.semilogy() # Escala log para ver melhor
        
        output_plot = "validate_stability_plot.png"
        plt.savefig(output_plot)
        print(f"\n📈 Gráfico salvo em: {output_plot}")
    except Exception as e:
        print(f"Erro ao plotar: {e}")

if __name__ == "__main__":
    test_physics_core()
    test_stability_auditor()
