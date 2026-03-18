from sub_qn_1.util import get_spark, read_json_dynamic
from util import compare_explode_functions


def main():
    spark = get_spark("q4_sub_4")
    source_df = read_json_dynamic(spark, "src/question_4/input/employee_nested.json")
    explode_df, explode_outer_df, posexplode_df = compare_explode_functions(source_df)
    explode_df.show(truncate=False)
    explode_outer_df.show(truncate=False)
    posexplode_df.show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
