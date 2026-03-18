from src.question_3.sub_qn_1.util import get_df, get_spark
from src.question_3.sub_qn_2.util import rename_cols
from util import add_login_date


def main():
    spark = get_spark("q3_login_date")
    df = rename_cols(get_df(spark))
    add_login_date(df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
