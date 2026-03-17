from pyspark.sql.functions import array_contains, col, collect_set, size


def only_iphone13(df):
    agg_df = df.groupBy("customer").agg(collect_set("product_model").alias("products"))
    return agg_df.filter((size(col("products")) == 1) & array_contains(col("products"), "iphone13")).select("customer")
