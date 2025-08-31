# 🔭 Hubble RGB Processor - Sistema Inteligente de Processamento Astronômico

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

```bash
pip install -r requirements.txt
```

**Dependências principais:**
```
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
```

### 2. Executar a Aplicação

#### Opção 1: Interface Completa (Recomendado)
```bash
python run.py
# ou
python app.py
```

#### Opção 2: Testes e Demonstrações
```bash
# Teste do classificador inteligente
python smart_hubble_selector.py

# Teste do sistema completo
python teste_sistema_inteligente.py

# Debug de observações
python debug_observations.py

# Teste rápido do classificador
python teste_classificador_rapido.py
```

A aplicação estará disponível em `http://localhost:7860`

### 3. Configuração da API

A chave da API OpenRouter já está configurada no arquivo `config.py`. Para alterar:

```python
OPENROUTER_API_KEY = "sua-chave-aqui"
```

## 🎯 Fluxo de Uso Inteligente

### 1. **📡 Aba "Hubble → RGB"**
- Digite o nome do alvo (ex: "M42", "NGC 1300", "SN 1987A")
- ✅ **Marque "Gerar versão 16:9 automaticamente"** (recomendado)
- Clique em "🚀 Processar Hubble"
- O sistema automaticamente:
  - 🧠 Analisa milhares de observações disponíveis
  - 🎯 Seleciona a melhor combinação RGB
  - 📥 Baixa apenas os dados necessários
  - 🎨 Cria composição RGB profissional
  - 🎬 Gera versão 16:9 automaticamente

### 2. **🤖 Aba "Enhancement IA"**
- Selecione a imagem RGB gerada (formato 16:9 recomendado)
- Personalize o prompt de enhancement (opcional)
- Clique em "🚀 Aplicar Enhancement"
- Receba análise técnica + imagem refinada pelo Gemini 2.5

### 3. **🎭 Aba "Gerar com Prompt"**
- Digite uma descrição astronômica detalhada
- Clique em "🎨 Gerar Imagem"
- Receba imagem gerada com qualidade científica

## 🧠 Sistema de Classificação Inteligente

### **Como o Sistema Decide**

**1. 📊 Análise Automática:**
```
🔍 Busca observações → 📊 Análise de qualidade → 🎯 Classificação RGB
        ↓                       ↓                        ↓
📈 Score calculado → 🏆 Recomendações → 📥 Download otimizado
```

**2. 🎯 Critérios de Qualidade:**
- **Instrumento**: WFC3/UVIS (10) > WFC3/IR (9) > ACS/WFC (8) > WFPC2 (6)
- **Potencial RGB**: Filtros mapeados para canais R/G/B com pesos
- **Exposição**: Tempo de exposição normalizado
- **Era**: Dados modernos recebem bonus

**3. 🏆 Estratégias de Recomendação:**
- **RGB Completo**: Melhor combinação R+G+B disponível
- **Mesmo Instrumento**: Consistência máxima
- **Máxima Qualidade**: Observações com maior score individual

### **Exemplo de Análise - M42:**
```
📊 ANÁLISE INTELIGENTE: M42
📡 Total de observações: 1815
🔬 Instrumentos únicos: 27
🎨 Candidatos RGB: R=167, G=324, B=41

🏆 RECOMENDAÇÃO: RGB Completo (Score: 45.0)
   R: WFC3/UVIS | F658N | Score: 15.0
   G: WFC3/UVIS | F656N | Score: 15.0  
   B: WFC3/UVIS | F336W | Score: 15.0
```

## 📁 Estrutura do Projeto

```
scientific/
├── 🚀 EXECUÇÃO
│   ├── run.py                     # Script principal de inicialização
│   ├── app.py                     # Interface Gradio completa
│   └── examples.py                # Exemplos e demonstrações
│
├── 🧠 CORE INTELIGENTE
│   ├── smart_hubble_selector.py   # Seleção inteligente de dados
│   ├── hubble_processor.py        # Processamento com IA integrada
│   ├── openrouter_client.py       # Cliente OpenAI/OpenRouter
│   └── converter_16_9.py          # Conversão automática 16:9
│
├── 🔧 CONFIGURAÇÃO
│   ├── config.py                  # Configurações e API keys
│   └── requirements.txt           # Dependências Python
│
├── 🧪 TESTES E DEBUG
│   ├── teste_sistema_inteligente.py    # Teste completo
│   ├── debug_observations.py           # Debug de dados MAST
│   ├── teste_classificador_rapido.py   # Teste do classificador
│   └── verificar_16_9.py              # Verificação formato 16:9
│
├── 📂 DADOS E SAÍDAS
│   └── hst_downloads/             # Imagens geradas (auto-criado)
│       ├── *_rgb.png             # Imagens RGB originais
│       ├── *_16x9.png            # Versões cinema 16:9
│       └── *_enhanced.png        # Versões com IA
│
└── 📚 DOCUMENTAÇÃO
    ├── README.md                  # Este arquivo
    ├── START_HERE.md             # Guia rápido
    └── classificacao.md          # Detalhes do sistema
```

## 🛠️ Tecnologias Utilizadas

### **Backend Científico**
- **Python 3.10+**: Linguagem base
- **Astroquery**: Interface para MAST/HLA
- **Astropy**: Processamento FITS profissional
- **NumPy**: Computação numérica otimizada
- **Matplotlib**: Stretch fotométrico científico
- **Pandas**: Análise de dados das observações

### **IA e Processamento**
- **OpenAI Library**: Cliente oficial para OpenRouter
- **Gemini 2.5 Flash Image**: Modelo multimodal avançado
- **Pillow (PIL)**: Processamento de imagens
- **Converter 16:9**: Sistema próprio de conversão

### **Interface e Experiência**
- **Gradio**: Framework web moderno
- **HTML/CSS**: Interface responsiva
- **Feedback em Tempo Real**: Progress bars e status

## 🎬 Sistema de Conversão 16:9

### **Características Técnicas**
- **Detecção automática** de bordas cinzas
- **Crop inteligente** preservando conteúdo astronômico
- **Upscaling de qualidade** com filtro Lanczos
- **Múltiplas resoluções**: 1080p e 4K

### **Processo Automático**
```
📸 Imagem Original → 🔍 Detecção de Bordas → ✂️ Crop Inteligente
        ↓                    ↓                      ↓
🎯 Proporção 16:9 → 📐 Redimensionamento → 💾 Salvamento Otimizado
```

### **Exemplo de Resultado**
```
🖼️  CONVERSÃO 16:9 AUTOMÁTICA
📁 Original: (1024, 1024) - Proporção 1.00:1
📁 Cinema:   (1920, 1080) - Proporção 1.78:1 ✅
📊 Qualidade: Bordas removidas, conteúdo preservado
```

## 🔧 Configurações Avançadas

### **Mapeamento RGB Inteligente**
```python
rgb_filters = {
    'R': ['F814W', 'F775W', 'F850LP', 'F658N', 'F673N'],  # Infravermelho/H-alpha
    'G': ['F606W', 'F555W', 'F547M', 'F656N', 'F502N'],   # Verde/OIII
    'B': ['F475W', 'F438W', 'F435W', 'F336W', 'F275W']    # Azul/UV
}
```

### **Prioridade de Instrumentos**
```python
instrument_priority = {
    'WFC3/UVIS': 10,  # Máxima qualidade
    'WFC3/IR': 9,     # Infravermelho moderno
    'ACS/WFC': 8,     # Campo amplo
    'ACS/HRC': 7,     # Alta resolução
    'WFPC2': 6,       # Clássico confiável
    'NICMOS': 5       # Infravermelho legacy
}
```

### **Tipos de Produtos Preferidos**
1. **DRZ/DRC** - Produtos drizzled (máxima qualidade)
2. **FLT/FLC** - Produtos calibrados
3. **HAP SVM** - Single Visit Mosaics

## 📊 Fontes de Dados Científicos

### **Arquivos Oficiais**
- **[MAST](https://archive.stsci.edu)**: Arquivo principal do Hubble
- **[HLA](https://hla.stsci.edu)**: Hubble Legacy Archive (até 2017)
- **[HAP](https://archive.stsci.edu/hlsp/hap)**: Hubble Advanced Products

### **Cobertura Temporal**
- **MAST**: 1990 - presente (dados completos)
- **HLA**: 1990 - 2017 (produtos legacy)
- **HAP**: 2017 - presente (mosaicos avançados)

## 🎨 Processamento Científico

### **Stretch Fotométrico Profissional**
```python
# ZScale: Escala baseada em percentis estatísticos
interval = ZScaleInterval()

# Asinh: Stretch não-linear preservando detalhes
stretch = AsinhStretch()

# Normalização combinada
norm = ImageNormalize(data, interval=interval, stretch=stretch)
```

### **Composição RGB Avançada**
- **Equalização de dimensões**: Crop automático para tamanhos compatíveis
- **Normalização independente**: Cada canal otimizado individualmente
- **Fallback inteligente**: Duplicação de canais se necessário
- **Qualidade de saída**: 150 DPI, compressão otimizada

## 🤖 Integração com IA

### **Modelo Gemini 2.5 Flash Image**
- **Nome código**: "Nano Banana"
- **Modalidades**: Texto + Imagem simultâneas
- **Especialização**: Enhancement astronômico

### **Prompts Otimizados**
```python
enhancement_prompt = """
Faça um tone-mapping limpo e realce nebulosidade sutil,
preservando estrelas pontuais e evitando halos.
Balanceie cores em estilo 'Hubble palette' sem saturar demais.
Nenhuma alucinação: mantenha morfologia do objeto original.
"""

analysis_prompt = """
Analise esta imagem astronômica em detalhes técnicos.
Descreva tipo de objeto, características visuais,
cores e estruturas observadas, qualidade da imagem.
Seja científico e preciso.
"""
```

## 🔍 Exemplos de Uso

### **Alvos Populares Testados**
- **M42** (Nebulosa de Órion): 1815 observações → RGB completo WFC3/UVIS
- **NGC 1300** (Galáxia Espiral): 94 observações → RGB otimizado
- **M51** (Galáxia do Remoinho): Rica em dados infravermelhos
- **SN 1987A** (Supernova): Dados históricos únicos

### **Resultados Típicos**
```
🎯 M42 - Processamento Completo:
   📊 Análise: 1815 observações → 3 recomendações
   ⏱️  Tempo: ~2 minutos (download + processamento)
   📁 Saídas: RGB original + 16:9 + enhanced
   🎬 Formato: 1920x1080 (cinema quality)
```

## 🐛 Troubleshooting

### **Problemas Comuns e Soluções**

**1. "Nenhuma observação HST encontrada"**
```bash
✅ Solução:
- Verifique ortografia do alvo
- Use nomes alternativos (ex: "Orion Nebula" → "M42")
- Tente coordenadas: "05:35:12 -05:23:14"
- Aumente raio de busca no código
```

**2. "Seleção inteligente falhou"**
```bash
✅ Solução:
- Sistema volta automaticamente para método tradicional
- Verifique conexão com MAST
- Tente alvos com mais dados (M42, NGC 1300)
```

**3. "Erro na conversão 16:9"**
```bash
✅ Solução:
- Desmarque checkbox "Gerar versão 16:9"
- Verifique espaço em disco
- Use converter_16_9.py manualmente
```

**4. "Enhancement com IA falhou"**
```bash
✅ Solução:
- Verifique chave OpenRouter em config.py
- Reduza tamanho da imagem se muito grande
- Tente prompt mais simples
```

### **Debug Avançado**
```bash
# Verificar estrutura dos dados
python debug_observations.py

# Testar classificador isoladamente
python teste_classificador_rapido.py

# Verificar formato das imagens
python verificar_16_9.py

# Teste completo do sistema
python teste_sistema_inteligente.py
```

## 📈 Roadmap e Melhorias Futuras

### **🚧 Em Desenvolvimento**
- [ ] **Cache inteligente** de observações analisadas
- [ ] **Batch processing** para múltiplos alvos
- [ ] **Comparação lado-a-lado** original vs enhanced
- [ ] **Export FITS** processado para uso científico

### **🔮 Planejado**
- [ ] **Suporte Webb Space Telescope** (JWST)
- [ ] **Mosaicos automáticos** para alvos extensos
- [ ] **API REST** para integração externa
- [ ] **Plugin Astropy/Photutils** para análise

### **💡 Ideias Futuras**
- [ ] **Machine Learning** para classificação de objetos
- [ ] **Realidade Virtual** para visualização 3D
- [ ] **Colaboração científica** com upload/share
- [ ] **Mobile app** para acesso remoto

## 🏆 Reconhecimentos

### **Dados Científicos**
- **NASA/ESA Hubble Space Telescope**
- **Space Telescope Science Institute (STScI)**
- **Mikulski Archive for Space Telescopes (MAST)**

### **Tecnologias**
- **Astropy Community** - Ferramentas astronômicas
- **OpenRouter** - Acesso democratizado à IA
- **Google Gemini** - Modelo multimodal avançado
- **Gradio Team** - Framework web intuitivo

## 📄 Licença e Uso

Este projeto é desenvolvido para **fins educacionais e de pesquisa**. 

**⚠️ Importante:**
- Respeite os **termos de uso do MAST/STScI**
- Cite adequadamente dados do Hubble em publicações
- Use **OpenRouter** conforme seus termos de serviço
- **Não redistribua** dados FITS sem autorização

**✅ Uso Permitido:**
- Pesquisa acadêmica e educacional
- Divulgação científica e astronomia amadora
- Desenvolvimento de ferramentas similares
- Contribuições open-source para o projeto

## 🤝 Contribuições

**Contribuições são muito bem-vindas!** 

### **Como Contribuir:**
1. 🍴 **Fork** o repositório
2. 🌿 Crie uma **branch** para sua feature
3. 💻 **Desenvolva** com testes
4. 📝 **Documente** mudanças
5. 🔄 Abra um **Pull Request**

### **Áreas de Contribuição:**
- 🐛 **Bug fixes** e otimizações
- 🎨 **Melhorias na interface** Gradio
- 🧠 **Algoritmos de classificação** mais inteligentes
- 📊 **Novos tipos de análise** científica
- 🌍 **Internacionalização** (i18n)

### **Reportar Problemas:**
Abra **issues** detalhadas com:
- Sistema operacional e versão Python
- Logs de erro completos
- Passos para reproduzir o problema
- Alvos astronômicos testados

---

## 🌟 **Desenvolvido com ❤️ para a comunidade astronômica**

**Este sistema representa o estado da arte em processamento automatizado de dados do Hubble, combinando ciência de dados, inteligência artificial e paixão pela astronomia.**

### **📞 Contato e Suporte**
- 🐛 **Issues**: Para bugs e problemas técnicos
- 💡 **Discussions**: Para ideias e melhorias
- 📧 **Email**: Para colaborações científicas
- 🌐 **Wiki**: Documentação técnica detalhada

**🚀 Explore o cosmos com tecnologia de ponta!**