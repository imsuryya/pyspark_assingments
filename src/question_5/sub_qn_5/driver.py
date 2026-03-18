from sub_qn_1.util import create_input_dfs, get_spark
from util import reorder_employee_columns


def main():
    spark = get_spark("q5_sub_5")
    employee_df, _, _ = create_input_dfs(spark)
    reorder_employee_columns(employee_df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
