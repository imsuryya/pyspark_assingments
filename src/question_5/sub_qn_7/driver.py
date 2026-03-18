from sub_qn_1.util import create_input_dfs, get_spark
from util import replace_state_with_country_name


def main():
    spark = get_spark("q5_sub_7")
    employee_df, _, country_df = create_input_dfs(spark)
    replace_state_with_country_name(employee_df, country_df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
