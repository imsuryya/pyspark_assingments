from sub_qn_1.util import create_input_dfs, get_spark
from util import employee_names_start_with_m


def main():
    spark = get_spark("q5_sub_3")
    employee_df, department_df, _ = create_input_dfs(spark)
    employee_names_start_with_m(employee_df, department_df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
