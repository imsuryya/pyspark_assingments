from src.question_1.sub_qn_1.util import get_purchase_df, get_spark
from util import upgrade_to_iphone14


def main():
    spark = get_spark("upgrade_to_iphone14")
    purchase_data_df = get_purchase_df(spark)
    upgrade_to_iphone14(purchase_data_df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
