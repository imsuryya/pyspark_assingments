from sub_qn_1.util import create_input_dfs, get_spark
from util import avg_salary_by_department


def main():
    spark = get_spark("q5_sub_2")
    employee_df, _, _ = create_input_dfs(spark)
    avg_salary_by_department(employee_df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
