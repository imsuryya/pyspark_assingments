from util import get_spark, get_purchase_df, get_product_df


def main():
    spark = get_spark("creation")
    purchase_data_df = get_purchase_df(spark)
    product_data_df = get_product_df(spark)
    purchase_data_df.show(truncate=False)
    product_data_df.show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
