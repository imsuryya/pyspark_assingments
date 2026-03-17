from pyspark.sql.functions import col, countDistinct


def new_products(prod_df, pur_df):
    total_products = prod_df.select("product_model").distinct().count()
    return (
        pur_df.groupBy("customer")
        .agg(countDistinct(col("product_model")).alias("product_count"))
        .filter(col("product_count") == total_products)
        .select("customer")
    )
