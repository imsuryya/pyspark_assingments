from util import get_df, get_spark


def main():
    spark = get_spark("q3_create")
    df = get_df(spark)
    df.show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
