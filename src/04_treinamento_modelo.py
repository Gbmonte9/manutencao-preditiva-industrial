import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from utils import get_project_paths

paths = get_project_paths()
csv_path = os.path.join(paths["data_proc"], "base_ml_consolidada.csv")
df = pd.read_csv(csv_path)

features = [c for c in ["temperatura_c", "vibracao_mm_s", "pressao_bar", "corrente_a", "rotacao_rpm", "temp_media_24h", "vib_media_24h", "delta_temp_24h"] if c in df.columns]
target = "nivel_risco" if "nivel_risco" in df.columns else "falha"

X = df[features].fillna(0)
y = df[target].astype(str)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y if y.nunique() > 1 else None)
clf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
clf.fit(X_train, y_train)
preds = clf.predict(X_test)

print(classification_report(y_test, preds, zero_division=0))