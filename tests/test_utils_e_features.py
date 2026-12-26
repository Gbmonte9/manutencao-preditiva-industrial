import os
from pyspark.sql import functions as F
from pyspark.sql.window import Window
from src.utils import get_project_paths


def test_get_project_paths_contem_chaves_obrigatorias():
    paths = get_project_paths()
    for chave in ("root", "data_raw", "data_proc", "docs_figs"):
        assert chave in paths
        assert isinstance(paths[chave], str)
        assert len(paths[chave]) > 0


def test_janela_movel_nao_vaza_entre_maquinas(spark_test):
    rows = [
        ("M1", "2026-01-01 00:00:00", 50.0, 1.0),
        ("M1", "2026-01-01 01:00:00", 60.0, 2.0),
        ("M2", "2026-01-01 00:00:00", 100.0, 9.0),
    ]
    df = spark_test.createDataFrame(
        rows, ["machine_id", "timestamp", "temperatura_c", "vibracao_mm_s"]
    ).withColumn("timestamp", F.to_timestamp("timestamp"))

    w24 = Window.partitionBy("machine_id").orderBy("timestamp").rowsBetween(-23, 0)
    df_feat = df.withColumn("temp_media_24h", F.avg("temperatura_c").over(w24)).withColumn(
        "delta_temp_24h", F.col("temperatura_c") - F.col("temp_media_24h")
    )

    m2_row = df_feat.filter(F.col("machine_id") == "M2").collect()[0]
    assert m2_row["temp_media_24h"] == 100.0
    assert m2_row["delta_temp_24h"] == 0.0