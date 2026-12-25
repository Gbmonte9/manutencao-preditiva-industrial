import os
from pyspark.sql import functions as F
from pyspark.sql.window import Window
from utils import get_project_paths, get_spark

paths = get_project_paths()
os.makedirs(paths["data_proc"], exist_ok=True)
spark = get_spark("03_Feature_Engineering")

df = spark.read.parquet(os.path.join(paths["data_proc"], "sensores_limpos.parquet"))
w24 = Window.partitionBy("machine_id").orderBy("timestamp").rowsBetween(-23, 0)

df_feat = (
    df.withColumn("temp_media_24h", F.avg("temperatura_c").over(w24))
      .withColumn("vib_media_24h", F.avg("vibracao_mm_s").over(w24))
      .withColumn("delta_temp_24h", F.col("temperatura_c") - F.col("temp_media_24h"))
)

# Se ainda não houver target real, crie apenas um rascunho documentado como provisório
if "nivel_risco" not in df_feat.columns and "falha" in df_feat.columns:
    df_feat = df_feat.withColumn("nivel_risco", F.when(F.col("falha") == 1, "alto").otherwise("baixo"))

out_csv = os.path.join(paths["data_proc"], "base_ml_consolidada.csv")
df_feat.toPandas().to_csv(out_csv, index=False)
print(f"✅ Base consolidada salva em: {out_csv}")
spark.stop()