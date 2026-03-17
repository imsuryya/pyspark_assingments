from pyspark.sql import SparkSession

from purchase_analysis.util.data_builder import create_dataframes
from purchase_analysis.util.queries import (
    customers_bought_all_models,
    customers_only_iphone13,
    customers_upgraded_iphone13_to_iphone14,
)


spark = SparkSession.builder.appName("purchase-analysis").getOrCreate()

purchase_data_df, product_data_df = create_dataframes(spark)

only_iphone13_df = customers_only_iphone13(purchase_data_df)
upgraded_iphone13_to_iphone14_df = customers_upgraded_iphone13_to_iphone14(purchase_data_df)
customers_bought_all_models_df = customers_bought_all_models(purchase_data_df, product_data_df)

print("purchase_data_df")
purchase_data_df.show(truncate=False)

print("product_data_df")
product_data_df.show(truncate=False)

print("customers who bought only iphone13")
only_iphone13_df.show(truncate=False)

print("customers who upgraded from iphone13 to iphone14")
upgraded_iphone13_to_iphone14_df.show(truncate=False)

print("customers who bought all models in product_data_df")
customers_bought_all_models_df.show(truncate=False)

spark.stop()
