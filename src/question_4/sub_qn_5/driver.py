from sub_qn_1.util import get_spark, read_json_dynamic
from sub_qn_2.util import flatten_employee_df
from util import filter_by_id


def main():
    spark = get_spark("q4_sub_5")
    source_df = read_json_dynamic(spark, "src/question_4/input/employee_nested.json")
    flattened_df = flatten_employee_df(source_df)
    filter_by_id(flattened_df, "0001").show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
