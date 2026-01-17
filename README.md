# HubbleGenerator v2.0: Entropic Discovery Engine

![License](https://img.shields.io/badge/license-MIT-blue.svg) ![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg) ![Physics](https://img.shields.io/badge/physics-Entropic%20Gravity-purple.svg) ![Status](https://img.shields.io/badge/status-Scientific%20Core%20Active-brightgreen.svg)

**HubbleGenerator** não é apenas um processador de imagens astronômicas. É uma plataforma de validação científica para a **Nova Física Unificada**, capaz de auditar dados reais do Telescópio Hubble para buscar evidências de Gravidade Entrópica e Harmônicos Omega.

---

## 🔬 O Laboratório de Descoberta

Nossa engine científica implementa as equações fundamentais da Gravidade Emergente (Verlinde, 2016) e da Escala Omega ($\Omega = 117.038$), permitindo testar hipóteses cosmológicas diretamente no seu computador.

### 1. Auditor de Estabilidade Galáctica

*The "Dark Matter Killer"*

Este módulo analisa curvas de rotação de galáxias e compara a estabilidade prevista por Newton versus Verlinde.

![Resultados de Estabilidade](validate_stability_plot.png)

> **Resultado Científico:** O gráfico acima (gerado pelo nosso sistema) demonstra que regiões externas de discos galácticos (R > 10kpc) são instáveis pela física Newtoniana ($Q < 1$), prevendo colapso. No entanto, a correção Entrópica recupera a estabilidade ($Q > 1$) sem adicionar nenhuma Matéria Escura, coincidindo com as observações reais.

### 2. Scanner Harmônico Omega

*The "Pattern Hunter"*

Este módulo busca assinaturas digitais da estrutura fractal do universo na distribuição de aglomerados estelares.

![Scan Omega](omega_scan_demo.png)

> **Resultado Científico:** O sistema detecta ressonâncias espaciais que se alinham com potências da constante fundamental $\Omega = 117.038$, sugerindo uma organização geométrica subjacente à formação estelar.

---

## 🛠️ Tecnologias

* **Core:** Python 3.9+
* **Astrofísica:** Astropy, Astroquery (MAST/HLA)
* **Ciência de Dados:** NumPy, SciPy, Pandas
* **Visão Computacional:** Scikit-Image (Blob Detection, Profiles)
* **Interface:** Gradio (Web UI Interativa)
* **IA:** OpenRouter (Integração com LLMs para análise semântica)

---

## 🚀 Instalação e Uso

### Pré-requisitos

Certifique-se de ter Python instalado.

```bash
pip install -r requirements.txt
```

### Executando o Laboratório

```bash
python run.py
```

Acesse a interface em `http://localhost:7860` e navegue até a aba **Laboratório de Descoberta**.

1. Carregue uma imagem do Hubble (ex: M101).
2. Insira a distância da galáxia (kpc).
3. Clique em **Auditar Estabilidade**.

---

## 📂 Estrutura do Projeto

* `/src/discovery`: Núcleo matemático da Nova Física (Physics Kernel).
* `/src/hubble_processor.py`: Motor de download e processamento RGB.
* `/docs`: Documentação científica detalhada.
* `/finetuning`: Corpus teórico (Física Unificada, Gravidade Entrópica).

---

## 📚 Referências Teóricas

Baseado nos trabalhos de Erik Verlinde sobre Gravidade Emergente e na Teoria da Unificação via Informação Geométrica.

* `FT-PHY-EG-001`: Fundamentos de Gravidade Entrópica.
* `FISICA_UNIFICADA_EXPLICADA.md`: O universo como processamento de informação.

---

*HubbleGenerator Project - Investigando a Geometria da Realidade*
