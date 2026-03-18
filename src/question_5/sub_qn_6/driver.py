from sub_qn_1.util import create_input_dfs, get_spark
from util import dynamic_joins


def main():
    spark = get_spark("q5_sub_6")
    employee_df, department_df, _ = create_input_dfs(spark)
    joined = dynamic_joins(employee_df, department_df)
    joined["inner"].show(truncate=False)
    joined["left"].show(truncate=False)
    joined["right"].show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
