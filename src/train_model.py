from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

ROOT = Path(__file__).resolve().parents[1]
FEATURES = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]
MODEL_PATH = ROOT / "models" / "crop_model.joblib"


def train():
    samples = pd.read_csv(ROOT / "data" / "crop_data.csv")
    train_x, test_x, train_y, test_y = train_test_split(
        samples[FEATURES], samples["label"], test_size=0.2,
        stratify=samples["label"], random_state=42,
    )
    model = RandomForestClassifier(n_estimators=250, random_state=42)
    model.fit(train_x, train_y)
    predictions = model.predict(test_x)
    print(f"{len(train_x)} training rows, {len(test_x)} held out.")
    print(f"Accuracy on this split: {accuracy_score(test_y, predictions):.1%}")
    print(classification_report(test_y, predictions))
    MODEL_PATH.parent.mkdir(exist_ok=True)
    joblib.dump(model, MODEL_PATH)


if __name__ == "__main__":
    train()
