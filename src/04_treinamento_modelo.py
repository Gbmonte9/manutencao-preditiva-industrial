import json
import os
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from utils import get_project_paths

paths = get_project_paths()
csv_path = os.path.join(paths["data_proc"], "base_ml_consolidada.csv")

if not os.path.exists(csv_path):
    raise FileNotFoundError(f"Base consolidada não encontrada: {csv_path}")

df = pd.read_csv(csv_path)

candidate_features = [
    "temperatura_c",
    "vibracao_mm_s",
    "pressao_bar",
    "corrente_a",
    "rotacao_rpm",
    "temp_media_24h",
    "vib_media_24h",
    "delta_temp_24h",
]
features = [c for c in candidate_features if c in df.columns]
if not features:
    raise ValueError("Nenhuma coluna de feature esperada foi encontrada em base_ml_consolidada.csv.")

target = "nivel_risco" if "nivel_risco" in df.columns else "falha"
if target not in df.columns:
    raise ValueError("Coluna alvo ('nivel_risco' ou 'falha') não encontrada na base.")

df = df.dropna(subset=[target])
X = df[features].fillna(0)
y = df[target].astype(str)

stratify_arg = y if y.value_counts().min() >= 2 else None
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=stratify_arg,
)

clf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
clf.fit(X_train, y_train)
preds = clf.predict(X_test)

report_dict = classification_report(y_test, preds, output_dict=True, zero_division=0)
report_txt = classification_report(y_test, preds, zero_division=0)
print(report_txt)

os.makedirs(paths["data_proc"], exist_ok=True)
out_metrics = os.path.join(paths["data_proc"], "metricas_baseline_rf.json")
with open(out_metrics, "w", encoding="utf-8") as f:
    json.dump(
        {
            "target": target,
            "features_usadas": features,
            "n_linhas_treino": len(X_train),
            "n_linhas_teste": len(X_test),
            "classification_report": report_dict,
        },
        f,
        indent=2,
        ensure_ascii=False,
    )
print(f"✅ Métricas salvas em: {out_metrics}")