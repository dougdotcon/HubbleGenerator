# 🔭 HubbleRgbProcessor - Intelligent Astronomical Processing System

A comprehensive, intelligent system for retrieving real Hubble Space Telescope data, creating professional RGB photometric composites, and refining images using Artificial Intelligence with the Gemini 2.5 Flash Image model.

![Orion Nebula processed by the system](hst_downloads/M42_enhanced_16x9_1080p.png)
*Orion Nebula (M42) automatically processed - Cinema 16:9 Full HD format*

## ✨ Key Features

### 🧠 **Intelligent Data Selection**
- **Automatic classification** of thousands of Hubble observations
- **Quality analysis** based on instrument, exposure, and RGB potential
- **Optimized recommendations** for maximum scientific and visual quality
- **Detailed reports** on available options

### 🌌 **Advanced Scientific Processing**
- **Real data retrieval** via MAST (Mikulski Archive for Space Telescopes)
- **Drizzled products** prioritization (DRZ/DRC) for highest quality
- **Professional photometric stretch** (Asinh + ZScale)
- **RGB composition** with automatic dimension equalization

### 🎬 **Automatic Cinema Format**
- **16:9 conversion** for all generated images
- **Intelligent detection and removal** of grey borders
- **Multiple resolutions**: Full HD (1920x1080) and 4K (3840x2160)
- **Quality preservation** with intelligent upscaling

### 🤖 **AI Enhancement**
- **Gemini 2.5 Flash Image** via OpenRouter (official OpenAI library)
- **Professional tone-mapping** preserving astronomical characteristics
- **Hubble Heritage palette** with scientific colors
- **Detailed technical analysis** of images

### 🖥️ **Modern Interface**
- **Complete Gradio application** and intuitive interface
- **Real-time processing** with visual feedback
- **Specialized tabs**
- **16:9 checkbox** for automatic control

## 🚀 Installation and Execution

### 1. Install Dependencies

bash
pip install -r requirements.txt


**Main Dependencies:**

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


### 2. Run the Application

#### Option 1: Complete Interface (Recommended)
bash
python run.py
# or
python app.py


#### Option 2: Tests and Demonstrations
bash
# Test the smart classifier
python smart_hubble_selector.py

# Test the complete system
python teste_sistema_inteligente.py

# Debug observations
python debug_observations.py

# Fast classifier test
python teste_classificador_rapido.py


The application will be available at `http://localhost:7860`

### 3. API Configuration

The OpenRouter API key is already configured in `config.py`. To change it:

python
OPENROUTER_API_KEY = "your-key-here"


## 🎯 Smart Usage Flow

### 1. **📡 Tab "Hubble → RGB"**
- Enter the target name (e.g., "M42", "NGC 1300", "SN 1987A")
- ✅ **Check "Generate 16:9 automated version"** for cinema format
- Click "Search and Process"

### 2. **🤖 Tab "AI Enhance"**
- Upload your image
- Select enhancement prompt or use custom
- Click "Enhance with Gemini"

### 3. **📊 Tab "Data Analysis"**
- View detailed quality metrics
- Compare available filters
- Download raw data

## 📁 Project Structure


HubbleRgbProcessor/
├── app.py                  # Main Gradio interface
├── run.py                  # Alternative entry point
├── config.py               # API configuration
├── requirements.txt        # Dependencies
├── smart_hubble_selector.py # Intelligent classifier
├── hubble_api.py           # MAST data retrieval
├── image_processor.py      # RGB processing
├── ai_enhancer.py          # Gemini enhancement
└── README.md               # This file


## 🛠️ Technical Details

- **Data Source**: MAST (Mikulski Archive for Space Telescopes)
- **AI Model**: Gemini 2.5 Flash Image via OpenRouter
- **Processing**: Astropy + NumPy + Matplotlib
- **Interface**: Gradio 4.x
- **Output Format**: PNG, 16:9 aspect ratio, multiple resolutions

## 📝 License

This project is provided as-is for educational and scientific purposes.
