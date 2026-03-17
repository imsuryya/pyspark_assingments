from src.question_2.sub_qn_1.util import get_credit_card_dfs, get_spark
from util import num_part


def main():
    spark = get_spark("number_partitions")
    credit_card_df, _, _ = get_credit_card_dfs(spark)
    print(num_part(credit_card_df))
    spark.stop()


if __name__ == "__main__":
    main()
