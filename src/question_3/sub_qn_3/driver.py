from src.question_3.sub_qn_1.util import get_df, get_spark
from src.question_3.sub_qn_2.util import rename_cols
from util import last_7_days


def main():
    spark = get_spark("q3_last_7_days")
    df = rename_cols(get_df(spark))
    last_7_days(df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
