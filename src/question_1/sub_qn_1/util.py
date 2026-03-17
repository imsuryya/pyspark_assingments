from pyspark.sql import SparkSession
from pyspark.sql.types import IntegerType, StringType, StructField, StructType


def get_spark(session_name):
    return SparkSession.builder.appName(session_name).getOrCreate()


def get_purchase_df(spark):
    schema = StructType([
        StructField("customer", IntegerType(), False),
        StructField("product_model", StringType(), False),
    ])
    data = [
        (1, "iphone13"),
        (1, "dell i5 core"),
        (2, "iphone13"),
        (2, "dell i5 core"),
        (3, "iphone13"),
        (3, "dell i5 core"),
        (1, "dell i3 core"),
        (1, "hp i5 core"),
        (1, "iphone14"),
        (3, "iphone14"),
        (4, "iphone13"),
    ]
    return spark.createDataFrame(data, schema)


def get_product_df(spark):
    schema = StructType([
        StructField("product_model", StringType(), False),
    ])
    data = [
        ("iphone13",),
        ("dell i5 core",),
        ("dell i3 core",),
        ("hp i5 core",),
        ("iphone14",),
    ]
    return spark.createDataFrame(data, schema)
