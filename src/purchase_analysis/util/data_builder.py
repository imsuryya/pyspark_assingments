from pyspark.sql.types import IntegerType, StringType, StructField, StructType


purchase_schema = StructType([
    StructField("customer", IntegerType(), False),
    StructField("product_model", StringType(), False),
])

product_schema = StructType([
    StructField("product_model", StringType(), False),
])

purchase_data = [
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

product_data = [
    ("iphone13",),
    ("dell i5 core",),
    ("dell i3 core",),
    ("hp i5 core",),
    ("iphone14",),
]


def create_dataframes(spark):
    purchase_data_df = spark.createDataFrame(purchase_data, schema=purchase_schema)
    product_data_df = spark.createDataFrame(product_data, schema=product_schema)
    return purchase_data_df, product_data_df
