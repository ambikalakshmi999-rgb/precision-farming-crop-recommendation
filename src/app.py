import joblib
import pandas as pd
import streamlit as st

from database import init_db, recent_predictions, save_prediction
from train_model import FEATURES, MODEL_PATH

st.set_page_config(page_title="Crop field notebook")
st.title("Crop field notebook")
st.write("Enter a set of readings to see which crop label the model assigns. "
         "Each submission adds one row to the local field notebook.")
init_db()

if not MODEL_PATH.is_file():
    st.info("Train the model once from the repository root.")
    st.code("python src/train_model.py", language="bash")
else:
    with st.form("field_readings"):
        soil, weather = st.columns(2)
        with soil:
            st.subheader("Soil sample")
            nitrogen = st.number_input("Nitrogen (N)", 0.0, 200.0, 90.0)
            phosphorus = st.number_input("Phosphorus (P)", 0.0, 200.0, 40.0)
            potassium = st.number_input("Potassium (K)", 0.0, 250.0, 40.0)
            ph = st.number_input("Soil pH", 0.0, 14.0, 6.5, step=0.1)
        with weather:
            st.subheader("Weather readings")
            temperature = st.number_input("Temperature (°C)", 0.0, 50.0, 25.0)
            humidity = st.number_input("Humidity (%)", 0.0, 100.0, 65.0)
            rainfall = st.number_input("Rainfall (mm)", 0.0, 500.0, 100.0)
        submitted = st.form_submit_button("Classify and save", type="primary")
    if submitted:
        values = [nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]
        model = joblib.load(MODEL_PATH)
        inputs = pd.DataFrame([values], columns=FEATURES)
        crop = str(model.predict(inputs)[0])
        save_prediction(values, crop)
        st.success(f"Saved this sample as {crop}.")

st.subheader("Last five samples")
recent = recent_predictions()
if recent:
    st.dataframe(pd.DataFrame(recent), hide_index=True)
else:
    st.caption("Your first saved reading will appear here.")
st.caption("Classroom dataset. Nutrient units and the rainfall period are undocumented.")
