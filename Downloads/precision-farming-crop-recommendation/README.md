# Precision Farming – Crop Recommendation System

Python + SQL project that recommends suitable crops from soil and environmental conditions.

## Features
- Soil/environment input validation
- Random Forest crop recommendation
- Included sample dataset
- SQLite prediction history
- Streamlit web interface
- Model evaluation

## Run
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate
pip install -r requirements.txt
python src/train_model.py
streamlit run src/app.py
```

## Inputs
Nitrogen, Phosphorus, Potassium, temperature, humidity, pH and rainfall.

Educational/portfolio project. Replace the included sample dataset with a verified agricultural dataset before making real-world agronomic decisions.
