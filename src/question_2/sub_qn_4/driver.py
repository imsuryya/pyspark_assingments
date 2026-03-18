from src.question_2.sub_qn_1.util import get_credit_card_dfs, get_spark
from src.question_2.sub_qn_2.util import num_part
from src.question_2.sub_qn_3.util import increase
from util import decrease


def main():
    spark = get_spark("decrease_partitions")
    credit_card_df, _, _ = get_credit_card_dfs(spark)
    original_partitions = num_part(credit_card_df)
    increased_df = increase(credit_card_df)
    print(decrease(increased_df, original_partitions).rdd.getNumPartitions())
    spark.stop()


if __name__ == "__main__":
    main()
