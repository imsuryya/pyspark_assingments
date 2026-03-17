from util import get_credit_card_dfs, get_spark


def main():
    spark = get_spark("credit_card_creation")
    df1, df2, df3 = get_credit_card_dfs(spark)
    df1.show(truncate=False)
    df2.show(truncate=False)
    df3.show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
