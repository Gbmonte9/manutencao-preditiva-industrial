import glob
import os
import shutil

from pyspark.sql import functions as F
from pyspark.sql.window import Window
from utils import get_project_paths, get_spark

paths = get_project_paths()
os.makedirs(paths["data_proc"], exist_ok=True)
spark = get_spark("03_Feature_Engineering")

caminho_parquet = os.path.join(paths["data_proc"], "sensores_limpos.parquet")
df = spark.read.parquet(caminho_parquet)

if "timestamp" in df.columns:
    df = df.withColumn("timestamp", F.to_timestamp("timestamp"))

w24 = Window.partitionBy("machine_id").orderBy("timestamp").rowsBetween(-23, 0)

df_feat = df
if "temperatura_c" in df.columns:
    df_feat = df_feat.withColumn("temp_media_24h", F.avg("temperatura_c").over(w24))
    df_feat = df_feat.withColumn(
        "delta_temp_24h", F.col("temperatura_c") - F.col("temp_media_24h")
    )

if "vibracao_mm_s" in df.columns:
    df_feat = df_feat.withColumn("vib_media_24h", F.avg("vibracao_mm_s").over(w24))

# Rascunho provisório caso o alvo não exista na base consolidada
if "nivel_risco" not in df_feat.columns and "falha" in df.columns:
    df_feat = df_feat.withColumn(
        "nivel_risco",
        F.when(F.col("falha") == 1, "alto").otherwise("baixo"),
    )

if "timestamp" in df_feat.columns:
    df_feat = df_feat.withColumn(
        "timestamp", F.date_format("timestamp", "yyyy-MM-dd HH:mm:ss")
    )

tmp_dir = os.path.join(paths["data_proc"], "_tmp_base_ml_consolidada")
out_csv = os.path.join(paths["data_proc"], "base_ml_consolidada.csv")

if os.path.exists(tmp_dir):
    shutil.rmtree(tmp_dir)

try:
    (
        df_feat.coalesce(1)
        .write.mode("overwrite")
        .option("header", True)
        .csv(tmp_dir)
    )

    part_files = sorted(glob.glob(os.path.join(tmp_dir, "part-*.csv")))
    if not part_files:
        raise RuntimeError("Spark não gerou arquivo part-*.csv em base_ml_consolidada.")

    if os.path.exists(out_csv):
        os.remove(out_csv)

    shutil.move(part_files[0], out_csv)
    print(f"✅ Base consolidada salva em: {out_csv}")
finally:
    if os.path.exists(tmp_dir):
        shutil.rmtree(tmp_dir)
    spark.stop()