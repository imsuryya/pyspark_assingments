from sub_qn_1.util import get_spark, read_json_dynamic
from sub_qn_2.util import flatten_employee_df
from util import count_analysis


def main():
    spark = get_spark("q4_sub_3")
    source_df = read_json_dynamic(spark, "src/question_4/input/employee_nested.json")
    flattened_df = flatten_employee_df(source_df)
    print(count_analysis(source_df, flattened_df))
    spark.stop()


if __name__ == "__main__":
    main()
