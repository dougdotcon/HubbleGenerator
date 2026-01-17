# Planejamento: HubbleGenerator v2.0 "Entropic Edition"

Este documento detalha o brainstorming e o roteiro para integrar a "Nova Física" (Gravidade Entrópica, Escala Omega) ao HubbleGenerator.

## 1. Visão Geral
Transformar o HubbleGenerator de um visualizador passivo em uma ferramenta ativa de **análise e simulação entrópica**, permitindo que o usuário "veja" o universo através das lentes da Física da Informação.

## 2. Sugestões de Funcionalidades (Brainstorming)

### A. O Simulador de Verlinde (N-Body Simulation)
*Baseado em: `FT-PHY-EG-001` - Seções 4 e 5 (`PhysicsKernel`, `GalacticSimulation`)*

*   **O que é:** Uma nova aba "Simulador" no Gradio.
*   **Funcionalidade:** O usuário escolhe um tipo de galáxia (ex: Espiral) e roda uma simulação de N-Corpos em tempo real no navegador (ou renderizada no backend) comparando **Newton** vs **Verlinde**.
*   **Visualização:** Lado a lado. Esquerda: Galáxia "evaporando" (Newton sem matéria escura). Direita: Galáxia estável (Verlinde).
*   **Valor:** Prova visual e interativa da teoria "Gravidade é Entropia". Pode usar a imagem real do Hubble como "fundo" ou condição inicial comparativa.

### B. Filtro de Visão Entrópica (Mapa de Calor de Informação)
*Baseado em: Conceito de "Informação como Geometria"*

*   **O que é:** Um modo de visualização sobreposto à imagem RGB.
*   **Funcionalidade:** Calcular a entropia local da imagem (Shannon Entropy em janelas deslizantes) e gerar um mapa de calor.
*   **Insight:** Regiões de alta entropia (brilho difuso de gás) vs baixa entropia (estrelas pontuais).
*   **Física:** Interpretar visualmente onde a "densidade de informação" é maior, correlacionando com onde a gravidade emergente seria mais forte.

### C. Upscaling e Denoising "Omega-Holográfico"
*Baseado em: `FISICA_UNIFICADA_EXPLICADA.md` - Compressão Omega e Redes Holográficas*

*   **O que é:** Um pipeline de processamento de imagem customizado.
*   **Funcionalidade:** Implementar o algoritmo `omega_compress` (adaptado para 2D) para limpar o ruído das imagens do Hubble.
*   **Lógica:** O algoritmo preserva frequências espaciais alinhadas com potências de $\Omega = 117.038$ e descarta o resto como "ruído não-físico".
*   **Resultado:** Imagens "purificadas" matematicamente segundo a harmonia do universo.

### D. "Sonificação" das Esferas (Audio de Dados)
*Baseado em: Menções a "Música das Esferas" e frequências*

*   **O que é:** Converter a linha de varredura central da galáxia em áudio.
*   **Funcionalidade:** Mapear a luminosidade/massa para frequências, usando a escala Omega como base para a afinação.
*   **Experiência:** "Ouvir" a rotação da galáxia.

### E. Otimizador de Prompt "Personality-Physics"
*Baseado em: `finetuning/` personality adjustment*

*   **O que é:** Injeção de sistema nos prompts do Gemini.
*   **Funcionalidade:** O sistema "pensa" como um físico teórico adepto de Verlinde. Ao descrever a imagem, ele não fala de "berçários estelares" de forma poética comum, mas sim de "nós de condensação de informação" e "transições de fase do vácuo".

## 3. Matriz de Prioridade (Esforço x Impacto)

| Funcionalidade | Esforço | Impacto Educacional/Visual | Veredito |
| :--- | :---: | :---: | :---: |
| **Simulador de Verlinde** | Alto | Muito Alto | **Prioridade 1** |
| **Visão Entrópica** | Baixo | Médio | **Prioridade 2** |
| **Upscaling Omega** | Médio | Alto | **Prioridade 3** |
| **Sonificação** | Baixo | Baixo/Curiosidade | Backlog |

## 4. Plano de Implementação Imediata

Focaremos em transformar o app em um laboratório híbrido (Imagens Reais + Simulação Teórica).

1.  **Refatoração do Prompt (Personalidade):** Imediato. Alterar `src/openrouter_client.py` para injetar o contexto da Física Unificada.
2.  **Integração do Kernel de Física:** Portar o código de `FT-PHY-EG-001` para `src/physics_engine.py`.
3.  **Nova Aba no Gradio:** Criar a interface para rodar a simulação e gerar gráficos de curva de rotação (comparando com a imagem real se possível).
