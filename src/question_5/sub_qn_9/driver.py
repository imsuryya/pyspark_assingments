from sub_qn_1.util import create_input_dfs, get_spark
from sub_qn_7.util import replace_state_with_country_name
from sub_qn_8.util import lowercase_columns_and_add_load_date
from util import write_external_tables


def main():
    spark = get_spark("q5_sub_9")
    employee_df, _, country_df = create_input_dfs(spark)
    country_replaced_df = replace_state_with_country_name(employee_df, country_df)
    final_df = lowercase_columns_and_add_load_date(country_replaced_df)
    print(write_external_tables(final_df))
    spark.stop()


if __name__ == "__main__":
    main()
