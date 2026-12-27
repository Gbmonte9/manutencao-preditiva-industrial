import pytest
from pyspark.sql import SparkSession

@pytest.fixture(scope="session")
def spark_test():
    session = (
        SparkSession.builder.master("local[1]")
        .appName("pytest-iane-etapa4")
        .config("spark.ui.enabled", "false")
        .getOrCreate()
    )
    yield session
    session.stop()