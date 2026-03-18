from src.question_2.sub_qn_1.util import get_credit_card_dfs, get_spark
from util import mask_df


def main():
    spark = get_spark("mask_cards")
    credit_card_df, _, _ = get_credit_card_dfs(spark)
    mask_df(credit_card_df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
