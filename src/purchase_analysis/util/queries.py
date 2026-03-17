from pyspark.sql import functions as F



def customers_only_iphone13(purchase_data_df):
    return (
        purchase_data_df.groupBy("customer")
        .agg(
            F.countDistinct("product_model").alias("model_count"),
            F.max(F.when(F.col("product_model") == "iphone13", 1).otherwise(0)).alias("has_iphone13"),
        )
        .where((F.col("model_count") == 1) & (F.col("has_iphone13") == 1))
        .select("customer")
    )



def customers_upgraded_iphone13_to_iphone14(purchase_data_df):
    return (
        purchase_data_df.groupBy("customer")
        .agg(
            F.max(F.when(F.col("product_model") == "iphone13", 1).otherwise(0)).alias("has_iphone13"),
            F.max(F.when(F.col("product_model") == "iphone14", 1).otherwise(0)).alias("has_iphone14"),
        )
        .where((F.col("has_iphone13") == 1) & (F.col("has_iphone14") == 1))
        .select("customer")
    )



def customers_bought_all_models(purchase_data_df, product_data_df):
    total_models = product_data_df.select("product_model").distinct().count()
    return (
        purchase_data_df.join(product_data_df, "product_model", "inner")
        .groupBy("customer")
        .agg(F.countDistinct("product_model").alias("bought_models"))
        .where(F.col("bought_models") == total_models)
        .select("customer")
    )
