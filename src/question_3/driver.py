from src.question_3.sub_qn_1.util import get_df, get_spark
from src.question_3.sub_qn_2.util import rename_cols
from src.question_3.sub_qn_3.util import last_7_days
from src.question_3.sub_qn_4.util import add_login_date
from src.question_3.sub_qn_5.util import write_csv
from src.question_3.sub_qn_6.util import write_table


def main():
    spark = get_spark("question_3")

    source_df = get_df(spark)
    print("source dataframe")
    source_df.show(truncate=False)

    renamed_df = rename_cols(source_df)
    print("renamed dataframe")
    renamed_df.show(truncate=False)

    print("actions in last 7 days by user")
    last_7_days(renamed_df).show(truncate=False)

    login_df = add_login_date(renamed_df)
    print("dataframe with login_date")
    login_df.show(truncate=False)

    write_csv(login_df, "src/question_3/output/login_details_csv")

    spark.sql("CREATE DATABASE IF NOT EXISTS user")
    write_table(login_df)

    spark.stop()


if __name__ == "__main__":
    main()
