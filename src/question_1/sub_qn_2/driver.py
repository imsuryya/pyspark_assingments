from src.question_1.sub_qn_1.util import get_purchase_df, get_spark
from util import only_iphone13


def main():
    spark = get_spark("only_iphone13")
    purchase_data_df = get_purchase_df(spark)
    only_iphone13(purchase_data_df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
