from src.question_3.sub_qn_1.util import get_df, get_spark
from util import rename_cols


def main():
    spark = get_spark("q3_rename")
    df = get_df(spark)
    rename_cols(df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
