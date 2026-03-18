from src.question_2.sub_qn_1.util import get_credit_card_dfs, get_spark
from util import increase


def main():
    spark = get_spark("increase_partitions")
    credit_card_df, _, _ = get_credit_card_dfs(spark)
    print(increase(credit_card_df).rdd.getNumPartitions())
    spark.stop()


if __name__ == "__main__":
    main()
