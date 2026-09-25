from pathlib import Path
import joblib,streamlit as st
from database import init_db,save_prediction
ROOT=Path(__file__).resolve().parents[1]; MODEL=ROOT/"models/crop_model.joblib"
st.set_page_config(page_title="Crop Recommendation",page_icon="🌱")
st.title("🌱 Precision Farming – Crop Recommendation System")
init_db()
if not MODEL.exists():
    st.warning("Run `python src/train_model.py` first."); st.stop()
model=joblib.load(MODEL)
c1,c2=st.columns(2)
with c1:
    n=st.number_input("Nitrogen (N)",0.,200.,90.); p=st.number_input("Phosphorus (P)",0.,200.,40.)
    k=st.number_input("Potassium (K)",0.,250.,40.); temp=st.number_input("Temperature (°C)",0.,50.,25.)
with c2:
    humidity=st.number_input("Humidity (%)",0.,100.,65.); ph=st.number_input("Soil pH",0.,14.,6.5)
    rainfall=st.number_input("Rainfall (mm)",0.,500.,100.)
if st.button("Recommend Crop",type="primary"):
    values=[n,p,k,temp,humidity,ph,rainfall]
    rec=model.predict([values])[0]
    st.success(f"Recommended crop: **{rec.title()}**")
    save_prediction(values,rec)
