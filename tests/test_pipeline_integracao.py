import glob
import json
import shutil
from pyspark.sql import functions as F
from sklearn.ensemble import RandomForestClassifier


def test_integracao_parquet_csv_e_baseline_rf(spark_test, tmp_path):
    parquet_dir = tmp_path / "sensores_limpos.parquet"
    tmp_csv_dir = tmp_path / "_tmp_base_ml"
    out_csv = tmp_path / "base_ml_consolidada.csv"
    metrics_json = tmp_path / "metricas_baseline_rf.json"

    dados = [
        ("M1", "2026-01-01 00:00:00", 55.0, 1.2, "Normal"),
        ("M1", "2026-01-01 01:00:00", 68.0, 2.5, "Atenção"),
        ("M1", "2026-01-01 02:00:00", 85.0, 4.1, "Crítico"),
        ("M2", "2026-01-01 00:00:00", 54.0, 1.1, "Normal"),
        ("M2", "2026-01-01 01:00:00", 70.0, 2.8, "Atenção"),
        ("M2", "2026-01-01 02:00:00", 88.0, 4.5, "Crítico"),
    ]
    df = spark_test.createDataFrame(
        dados, ["machine_id", "timestamp", "temperatura_c", "vibracao_mm_s", "nivel_risco"]
    )
    df.write.mode("overwrite").parquet(str(parquet_dir))

    lido = spark_test.read.parquet(str(parquet_dir))
    lido.coalesce(1).write.mode("overwrite").option("header", True).csv(str(tmp_csv_dir))

    part_files = sorted(glob.glob(str(tmp_csv_dir / "part-*.csv")))
    assert part_files, "Spark não gerou part-*.csv"
    shutil.move(part_files[0], str(out_csv))
    shutil.rmtree(tmp_csv_dir, ignore_errors=True)

    assert out_csv.exists() and out_csv.stat().st_size > 0

    pdf = out_csv.read_text(encoding="utf-8").splitlines()
    assert len(pdf) == 7  # header + 6 linhas

    # Smoke test do classificador com amostra pequena
    X = [[55.0, 1.2], [68.0, 2.5], [85.0, 4.1], [54.0, 1.1], [70.0, 2.8], [88.0, 4.5]]
    y = ["Normal", "Atenção", "Crítico", "Normal", "Atenção", "Crítico"]
    clf = RandomForestClassifier(n_estimators=10, random_state=42)
    clf.fit(X, y)
    preds = clf.predict(X)
    assert len(preds) == len(y)

    metrics_json.write_text(
        json.dumps({"samples": len(y), "status": "ok"}, ensure_ascii=False),
        encoding="utf-8",
    )
    assert metrics_json.exists()