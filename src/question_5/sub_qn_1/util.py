from pyspark.sql import SparkSession
from pyspark.sql.types import IntegerType, StringType, StructField, StructType


def get_spark(name):
    return SparkSession.builder.appName(name).enableHiveSupport().getOrCreate()


def build_schema(schema_spec):
    type_map = {
        "string": StringType(),
        "int": IntegerType(),
        "integer": IntegerType(),
    }

    fields = []
    for col_name, col_type, nullable in schema_spec:
        fields.append(StructField(col_name, type_map[col_type.lower()], nullable))
    return StructType(fields)


def create_input_dfs(spark):
    employee_schema_spec = [
        ("employee_id", "int", False),
        ("employee_name", "string", False),
        ("department", "string", False),
        ("State", "string", False),
        ("salary", "int", False),
        ("Age", "int", False),
    ]

    department_schema_spec = [
        ("dept_id", "string", False),
        ("dept_name", "string", False),
    ]

    country_schema_spec = [
        ("country_code", "string", False),
        ("country_name", "string", False),
    ]

    employee_data = [
        (11, "james", "D101", "ny", 9000, 34),
        (12, "michel", "D101", "ny", 8900, 32),
        (13, "robert", "D102", "ca", 7900, 29),
        (14, "scott", "D103", "ca", 8000, 36),
        (15, "jen", "D102", "ny", 9500, 38),
        (16, "jeff", "D103", "uk", 9100, 35),
        (17, "maria", "D101", "ny", 7900, 40),
    ]

    department_data = [
        ("D101", "sales"),
        ("D102", "finance"),
        ("D103", "marketing"),
        ("D104", "hr"),
        ("D105", "support"),
    ]

    country_data = [
        ("ny", "newyork"),
        ("ca", "California"),
        ("uk", "Russia"),
    ]

    employee_df = spark.createDataFrame(employee_data, build_schema(employee_schema_spec))
    department_df = spark.createDataFrame(department_data, build_schema(department_schema_spec))
    country_df = spark.createDataFrame(country_data, build_schema(country_schema_spec))

    return employee_df, department_df, country_df
