from sub_qn_1.util import create_input_dfs, get_spark
from util import add_bonus


def main():
    spark = get_spark("q5_sub_4")
    employee_df, _, _ = create_input_dfs(spark)
    add_bonus(employee_df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
