# Precision farming crop recommendation

The Streamlit form collects nitrogen, phosphorus, potassium, temperature, humidity, pH and rainfall. A Random Forest trained on the bundled CSV predicts a crop label, and SQLite records prediction history.

![Local prediction form and result](docs/crop-form.png)

The application lives under `Downloads/precision-farming-crop-recommendation`. From that directory, create and activate a Python virtual environment, then run:

```sh
pip install -r requirements.txt
python src/train_model.py
streamlit run src/app.py
```

Training prints results from a stratified holdout from the included dataset and writes the model to `models/crop_model.joblib`. The holdout measures performance on that dataset. Regional growing conditions, dataset provenance and independent field validation would matter before using this tool for agronomic decisions.
