# 🌾⚡ AgriFlash

AgriFlash is a lightweight hackathon project built for the **NASA Space Apps Challenge 2025**.  
It provides quick irrigation insights for farmers using **Evapotranspiration (ET)** data.

- **Demo Mode** → Works offline with random ET values.
- **Live Mode** → Uses [NASA POWER API](https://power.larc.nasa.gov/docs/services/api/) (no API key needed).
- Always uses **yesterday’s data** to avoid missing values.

## 🚀 Setup & Run

```bash
# 1. Clone repo and enter folder
cd AgriFlash

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
# OR
source venv/bin/activate  # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run Streamlit app
streamlit run streamlit_app.py
