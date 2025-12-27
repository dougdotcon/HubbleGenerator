# 🔭 HubbleRgbProcessor - Sistema Inteligente de Processamento Astronômico

Sistema completo e inteligente para buscar dados reais do Hubble Space Telescope, criar composições RGB fotométricas profissionais e refinar imagens usando inteligência artificial com o modelo Gemini 2.5 Flash Image.

![Nebulosa de Órion processada pelo sistema](hst_downloads/M42_enhanced_16x9_1080p.png)
*Nebulosa de Órion (M42) processada automaticamente pelo sistema - formato cinema 16:9 Full HD*

## ✨ Funcionalidades Principais

### 🧠 **Seleção Inteligente de Dados**
- **Classificação automática** de milhares de observações do Hubble
- **Análise de qualidade** baseada em instrumento, exposição e potencial RGB
- **Recomendações otimizadas** para máxima qualidade científica e visual
- **Relatórios detalhados** das opções disponíveis

### 🌌 **Processamento Científico Avançado**
- **Busca real de dados** via MAST (Mikulski Archive for Space Telescopes)
- **Produtos drizzled** priorizados (DRZ/DRC) para máxima qualidade
- **Stretch fotométrico** profissional (Asinh + ZScale)
- **Composição RGB** com equalização automática de dimensões

### 🎬 **Formato Cinema Automático**
- **Conversão 16:9 automática** para todas as imagens geradas
- **Detecção e remoção** inteligente de bordas cinzas
- **Múltiplas resoluções**: Full HD (1920x1080) e 4K (3840x2160)
- **Qualidade preservada** com upscaling inteligente

### 🤖 **Enhancement com IA**
- **Gemini 2.5 Flash Image** via OpenRouter (biblioteca OpenAI oficial)
- **Tone-mapping profissional** preservando características astronômicas
- **Paleta Hubble Heritage** com cores científicas
- **Análise técnica** detalhada das imagens

### 🖥️ **Interface Moderna**
- **Aplicação Gradio** completa e intuitiva
- **Processamento em tempo real** com feedback visual
- **Múltiplas abas** especializadas
- **Checkbox 16:9** para controle automático

## 🚀 Instalação e Execução

### 1. Instalar Dependências

bash
pip install -r requirements.txt


**Dependências principais:**

astroquery>=0.4.6
astropy>=5.0
numpy>=1.21.0
matplotlib>=3.5.0
pillow>=9.0.0
python-dotenv>=0.19.0
requests>=2.28.0
gradio>=4.0.0
pandas>=1.5.0
openai>=1.0.0


### 2. Executar a Aplicação

#### Opção 1: Interface Completa (Recomendado)
bash
python run.py
# ou
python app.py


#### Opção 2: Testes e Demonstrações
bash
# Teste do classificador inteligente
python smart_hubble_selector.py

# Teste do sistema completo
python teste_sistema_inteligente.py

# Debug de observações
python debug_observations.py

# Teste rápido do classificador
python teste_classificador_rapido.py


A aplicação estará disponível em `http://localhost:7860`

### 3. Configuração da API

A chave da API OpenRouter já está configurada no arquivo `config.py`. Para alterar:

python
OPENROUTER_API_KEY = "sua-chave-aqui"


## 🎯 Fluxo de Uso Inteligente

### 1. **📡 Aba "Hubble → RGB"**
- Digite o nome do alvo (ex: "M42", "NGC 1300", "SN 1987A")
- ✅ **Marque "Gerar versão 16:9 automatizada"** para formato cinema
- Clique em "Buscar e Processar"

### 2. **🤖 Aba "Melhoria IA"**
- Envie sua imagem
- Selecione o prompt de melhoria ou use personalizado
- Clique em "Melhorar com Gemini"

### 3. **📊 Aba "Análise de Dados"**
- Visualize métricas detalhadas de qualidade
- Compare filtros disponíveis
- Baixe dados brutos

## 📁 Estrutura do Projeto


HubbleRgbProcessor/
├── app.py                  # Interface Gradio principal
├── run.py                  # Ponto de entrada alternativo
├── config.py               # Configuração da API
├── requirements.txt        # Dependências
├── smart_hubble_selector.py # Classificador inteligente
├── hubble_api.py           # Recuperação de dados MAST
├── image_processor.py      # Processamento RGB
├── ai_enhancer.py          # Melhoria Gemini
└── README.md               # Este arquivo


## 🛠️ Detalhes Técnicos

- **Fonte de Dados**: MAST (Mikulski Archive for Space Telescopes)
- **Modelo de IA**: Gemini 2.5 Flash Image via OpenRouter
- **Processamento**: Astropy + NumPy + Matplotlib
- **Interface**: Gradio 4.x
- **Formato de Saída**: PNG, proporção 16:9, múltiplas resoluções

## 📝 Licença

Este projeto é fornecido "como está" para fins educacionais e científicos.
