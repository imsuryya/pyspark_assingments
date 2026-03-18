from sub_qn_1.util import create_input_dfs, get_spark
from sub_qn_7.util import replace_state_with_country_name
from util import lowercase_columns_and_add_load_date


def main():
    spark = get_spark("q5_sub_8")
    employee_df, _, country_df = create_input_dfs(spark)
    country_replaced_df = replace_state_with_country_name(employee_df, country_df)
    lowercase_columns_and_add_load_date(country_replaced_df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
