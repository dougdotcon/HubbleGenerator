# Roteiro de Descoberta Científica (Hubble Discovery Engine)

Este documento define a estratégia para transformar o HubbleGenerator em uma ferramenta de **pesquisa automatizada** para validar a Nova Física (Gravidade Entrópica e Escala Omega).

O objetivo não é apenas visualizar, mas **auditar a realidade** comparando dados observados do Hubble com as previsões da teoria.

## 1. Módulos de Descoberta Propostos

### A. Auditor de Estabilidade Galáctica (The "Dark Matter Killer")

*Baseado em: `FT-PHY-EG-001` (Toomre Stability & Rotation Curves)*

**Hipótese:** Galáxias espirais observadas deveriam ser instáveis pela física Newtoniana (sem Matéria Escura), mas são estáveis. A estabilidade deve emergir naturalmente das equações entrópicas.

**Como vai funcionar:**

1. **Input:** O usuário seleciona uma galáxia espiral (face-on) no Hubble (ex: M101, M51).
2. **Processamento:**
    * Extrair perfil de luminosidade radial.
    * Estimar densidade superficial de massa $\Sigma(r)$ assumindo M/L constante para estrelas.
    * Calcular o **Parâmetro de Toomre Newtoniano** $Q_N(r)$. Se $Q_N < 1$, prever instabilidade/colapso.
    * Calcular o **Parâmetro de Toomre Entrópico** $Q_E(r)$ usando a frequência epicíclica modificada $\kappa_{eff}$.
3. **A Descoberta:**
    * Se o sistema encontrar regiões onde $Q_N < 1$ (instável) mas $Q_E > 1$ (estável), e a galáxia real for estável, isso é **evidência quantitativa** a favor da teoria.
    * O sistema gera um "Relatório de Anomalia" destacando: *"Newton prevê colapso em R=8kpc, mas dados confirmam estabilidade conformada por Verlinde."*

### B. Analisador de Harmônicos Omega (The "Pattern Hunter")

*Baseado em: `FISICA_UNIFICADA_EXPLICADA.md` (Omega = 117.038)*

**Hipótese:** A estrutura do universo segue uma hierarquia fractal baseada no escalar $\Omega$. Aglomerados estelares e regiões HII devem se distribuir em intervalos harmônicos dessa escala.

**Como vai funcionar:**

1. **Input:** Imagem de alta resolução de uma região de formação estelar (ex: Nebulosa da Tarântula, M42).
2. **Processamento:**
    * Detectar centróides de aglomerados estelares (blob detection).
    * Calcular todas as distâncias par-a-par entre clusters.
    * Gerar um histograma de distâncias.
3. **A Descoberta:**
    * Procurar picos no histograma que correspondam a múltiplos inteiros ou fracionários de uma escala base $L_0 \times \Omega^n$.
    * Validar estatisticamente (p-value) se o padrão é aleatório ou estruturado.
    * Output: *"Ressonância Omega-3 detectada com confiança de 99.8% na Nebulosa de Órion."*

### C. Detector de Lentes Fantasmas (The "Geometry Scanner")

*Baseado em: `Validation/06_Gravitational_Lensing`*

**Hipótese:** A Gravidade Entrópica prevê lentes gravitacionais mais fortes do que a massa visível sugeriria, mimetizando a Matéria Escura.

**Como vai funcionar:**

1. **Input:** Campos profundos (Hubble Deep Fields / Frontier Fields).
2. **Processamento:**
    * Identificar arcos gravitacionais em torno de galáxias elípticas.
    * Calcular a massa necessária para gerar o arco (Massa de Lente).
    * Comparar com a massa luminosa estimada (Massa Bariônica).
3. **A Descoberta:**
    * Plotar a discrepância.
    * Verificar se a curva de deflexão teórica de Verlinde (calculada pelo `PhysicsKernel`) ajusta melhor a posição do arco do que a curva Newtoniana.

## 2. Arquitetura Técnica

Será criado um novo pacote `src/discovery/`:

```
src/
  discovery/
    __init__.py
    physics_kernel.py   # O "Coração" (Fórmulas de Verlinde/Newton)
    stability.py        # Análise de Toomre Q
    omega_scanner.py    # Análise Harmônica/Fractal
    lensing.py          # Raytracing simplificado inversos
    report_generator.py # Criação de PDFs/MDs científicos
```

### Classes Principais

* **`PhysicsKernel`**: Implementação pura e otimizada (NumPy) das equações do `FT-PHY-EG-001`.
* **`DiscoverySession`**: Gerencia uma "sessão de pesquisa" onde o usuário define hipóteses e o sistema busca dados para testar.

## 3. Próximos Passos (Plano de Execução)

1. **Implementar `PhysicsKernel`**: Traduzir a matemática dos MDs para Python robusto e testado.
2. **MVP de Estabilidade**: Criar o script que analisa UMA galáxia (M101) e gera o gráfico de comparação Q-Parameter.
3. **Interface**: Adicionar aba "Discovery" no app para rodar essas análises em qualquer alvo baixado.

Este plano transforma o uso do software: de "Olhar Imagens" para "Fazer Ciência".
