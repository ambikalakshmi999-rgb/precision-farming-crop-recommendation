from pathlib import Path
import pandas as pd, joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,classification_report
ROOT=Path(__file__).resolve().parents[1]
df=pd.read_csv(ROOT/"data/crop_data.csv")
features=["N","P","K","temperature","humidity","ph","rainfall"]
X,y=df[features],df["label"]
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42,stratify=y)
model=RandomForestClassifier(n_estimators=250,random_state=42).fit(Xtr,ytr)
pred=model.predict(Xte)
print("Test accuracy:",round(accuracy_score(yte,pred),3))
print(classification_report(yte,pred))
(ROOT/"models").mkdir(exist_ok=True)
joblib.dump(model,ROOT/"models/crop_model.joblib")
