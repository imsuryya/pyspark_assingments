from util import create_input_dfs, get_spark


def main():
    spark = get_spark("q5_sub_1")
    employee_df, department_df, country_df = create_input_dfs(spark)
    employee_df.show(truncate=False)
    department_df.show(truncate=False)
    country_df.show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
