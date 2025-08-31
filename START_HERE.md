# 🚀 Início Rápido - Hubble RGB Processor

Bem-vindo! Este é um **MVP 100% funcional** para processamento de dados do Hubble Space Telescope com integração de IA.

## ⚡ Execução Rápida

### 1. Executar a Aplicação Web
```bash
python run.py
```

A aplicação abrirá automaticamente no navegador em `http://localhost:7860`

### 2. Testar Funcionalidades
```bash
# Testes básicos
python test_basic.py

# Exemplos interativos
python examples.py
```

## 🎯 Primeiro Uso

1. **Abra a aplicação** executando `python run.py`
2. **Vá para a aba "Hubble → RGB"**
3. **Digite "M42"** (Nebulosa de Órion) no campo de alvo
4. **Clique em "🚀 Processar Hubble"**
5. **Aguarde** o download e processamento (pode levar alguns minutos)
6. **Veja o resultado** da composição RGB
7. **Vá para "Enhancement IA"** para refinar com Gemini 2.5

## 📋 Funcionalidades Disponíveis

### 🌌 Processamento Hubble
- Busca automática de dados no MAST/HLA
- Download de arquivos FITS
- Composição RGB com stretch fotométrico
- Suporte a múltiplos alvos e coordenadas

### 🤖 Enhancement com IA
- Refinamento usando Gemini 2.5 Flash Image
- Preservação de morfologia astronômica
- Tone-mapping profissional
- Balanceamento de cores estilo Hubble

### 🎨 Geração Criativa
- Criação de imagens a partir de texto
- Prompts detalhados para resultados melhores
- Geração completamente nova

## 🔧 Solução de Problemas

### Se a aplicação não abrir
```bash
# Verifique se as dependências estão instaladas
python test_basic.py

# Execute diretamente
python app.py
```

### Se não encontrar dados
- Use coordenadas específicas: `"10:00:00 -20:00:00"`
- Tente alvos mais próximos: `"M42"`, `"NGC 1300"`
- Verifique conexão com internet

### Se houver erro na IA
- Verifique se a API key está configurada em `config.py`
- Aguarde alguns minutos e tente novamente
- Use prompts mais curtos se necessário

## 📚 Próximos Passos

1. **Explore alvos diferentes** na aba "Hubble → RGB"
2. **Experimente prompts** na aba "Enhancement IA"
3. **Gere imagens criativas** na aba "Gerar com Prompt"
4. **Veja os exemplos** executando `python examples.py`

## 💡 Dicas Úteis

- **Alvos recomendados**: M42, NGC 1300, M51, SN 1987A
- **Prompts curtos** funcionam melhor na IA
- **Arquivos grandes** podem demorar para processar
- **Resultados ficam salvos** em `hst_downloads/`

## 📞 Suporte

- Verifique os logs no terminal para erros detalhados
- Use `python examples.py` para testar funcionalidades isoladamente
- Arquivos de exemplo estão disponíveis para todos os módulos

---

**🎉 Pronto para explorar o universo com dados reais do Hubble!**
