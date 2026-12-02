# Crop field notebook

Enter seven soil and weather readings, save a crop prediction, then change one reading and compare the two rows. The Streamlit form keeps the five newest submissions visible. SQLite keeps the full history on the machine running the app.

## First run

From the repository root, create a Python environment:

```sh
python -m venv .venv
```

Activate it with `.venv\Scripts\Activate.ps1` in Windows PowerShell or `source .venv/bin/activate` on Linux or macOS. Then run:

```sh
python -m pip install -r requirements.txt
python src/train_model.py
python -m streamlit run src/app.py
```

For later sessions, the Streamlit command is enough. Retrain after changing the CSV or upgrading scikit-learn.

## Try a row

The first line of data in `data/crop_data.csv` is labelled `rice`. Enter its readings below and choose **Classify and save**. The saved row shows exactly what the model saw.

| N | P | K | Temperature (°C) | Humidity (%) | pH | Rainfall (mm) |
|---:|---:|---:|---:|---:|---:|---:|
| 88.27 | 38.27 | 38.89 | 27.40 | 79.11 | 5.98 | 208.31 |

## Reading the result

The CSV has 490 rows, with 35 for each of 14 crop labels. Training uses a fixed stratified split of 392 training rows and 98 held-out rows. The script prints the held-out scores before saving `models/crop_model.joblib`. Re-entering a CSV row is a quick check that the form works.

The file supplies no field locations, nutrient units or rainfall period, and includes humidity values above 100%. The model learns the labels in this teaching dataset. Its test score measures agreement on that split and gives no field validation for planting decisions.

## Saved runs

New checkouts store `crop_recommendations.db` at the repository root. If you upgraded from the old folder layout and your database still lives under `Downloads/precision-farming-crop-recommendation/`, the app reads and writes that file until you move it to the root. Stop the app before moving it.
