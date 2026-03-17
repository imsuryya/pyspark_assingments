from src.question_1.sub_qn_1.util import get_product_df, get_purchase_df, get_spark
from util import new_products


def main():
    spark = get_spark("new_products")
    purchase_data_df = get_purchase_df(spark)
    product_data_df = get_product_df(spark)
    new_products(product_data_df, purchase_data_df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
