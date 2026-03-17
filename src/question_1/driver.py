from src.question_1.sub_qn_1.util import get_product_df, get_purchase_df, get_spark
from src.question_1.sub_qn_2.util import only_iphone13
from src.question_1.sub_qn_3.util import upgrade_to_iphone14
from src.question_1.sub_qn_4.util import new_products


def main():
    spark = get_spark("question_1")

    purchase_data_df = get_purchase_df(spark)
    product_data_df = get_product_df(spark)

    print("purchase_data_df")
    purchase_data_df.show(truncate=False)

    print("product_data_df")
    product_data_df.show(truncate=False)

    print("customers who bought only iphone13")
    only_iphone13(purchase_data_df).show(truncate=False)

    print("customers who bought both iphone13 and iphone14")
    upgrade_to_iphone14(purchase_data_df).show(truncate=False)

    print("customers who bought all models listed in product_data_df")
    new_products(product_data_df, purchase_data_df).show(truncate=False)

    spark.stop()


if __name__ == "__main__":
    main()
