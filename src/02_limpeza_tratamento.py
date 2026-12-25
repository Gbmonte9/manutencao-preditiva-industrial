import os
from pyspark.sql import functions as F
from utils import get_project_paths, get_spark

paths = get_project_paths()
os.makedirs(paths["data_proc"], exist_ok=True)
spark = get_spark("02_Limpeza_Sensores")

df = spark.read.csv(os.path.join(paths["data_raw"], "sensores.csv"), header=True, inferSchema=True)
df = df.dropDuplicates(["machine_id", "timestamp"])

# Ajuste conforme colunas reais do CSV
numeric_cols = ["temperatura_c", "vibracao_mm_s", "pressao_bar", "corrente_a", "rotacao_rpm"]
for c in numeric_cols:
    if c in df.columns:
        df = df.withColumn(c, F.col(c).cast("double"))

df_clean = df.dropna(subset=["machine_id", "timestamp"])
df_clean.write.mode("overwrite").parquet(os.path.join(paths["data_proc"], "sensores_limpos.parquet"))
print("✅ Limpeza concluída.")
spark.stop()