import os
from pyspark.sql import SparkSession

def get_project_paths():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.abspath(os.path.join(base_dir, ".."))
    return {
        "root": root_dir,
        "data_raw": os.path.join(root_dir, "data", "base_sintetica_manutencao_preditiva"),
        "data_proc": os.path.join(root_dir, "data", "processado"),
        "docs_figs": os.path.join(root_dir, "docs", "figuras"),
    }

def get_spark(app_name="Iane_Manutencao_Preditiva"):
    return (
        SparkSession.builder
        .appName(app_name)
        .config("spark.sql.session.timeZone", "UTC")
        .getOrCreate()
    )