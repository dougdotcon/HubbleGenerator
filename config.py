# Configurações da aplicação
OPENROUTER_API_KEY = "sk-oraasdad

# Configurações do Hubble
DEFAULT_TARGET = "M42"
DOWNLOAD_DIR = "hst_downloads"

# Filtros preferenciais para composição RGB
PREFERRED_FILTERS = {
    "R": ["F814W", "F775W", "F850LP", "F673N", "F658N", "F625W"],
    "G": ["F606W", "F555W", "F547M", "F656N", "F502N"],
    "B": ["F438W", "F435W", "F475W", "F336W", "F275W", "F502N"]
}

# Tags para produtos drizzled
DRIZZLED_TAGS = {
    "productSubGroupDescription": ["DRZ", "DRC"],
    "productType": ["SCIENCE"]
}

# Instrumentos suportados
SUPPORTED_INSTRUMENTS = ["WFC3/UVIS", "WFC3/IR", "ACS/WFC", "WFPC2"]
