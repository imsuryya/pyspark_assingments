from src.question_3.sub_qn_1.util import get_df, get_spark
from src.question_3.sub_qn_2.util import rename_cols
from src.question_3.sub_qn_4.util import add_login_date
from util import write_csv


def main():
    spark = get_spark("q3_write_csv")
    df = add_login_date(rename_cols(get_df(spark)))
    write_csv(df, "src/question_3/output/login_details_csv")
    spark.stop()


if __name__ == "__main__":
    main()
