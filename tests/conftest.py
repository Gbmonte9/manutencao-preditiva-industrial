import pytest
from pyspark.sql import SparkSession


@pytest.fixture(scope="session")
def spark_test(tmp_path_factory):
    warehouse_dir = tmp_path_factory.mktemp("spark-warehouse")
    session = (
        SparkSession.builder.master("local[1]")
        .appName("pytest-iane-etapa4")
        .config("spark.ui.enabled", "false")
        .config("spark.sql.warehouse.dir", str(warehouse_dir))
        .getOrCreate()
    )
    yield session
    session.stop()