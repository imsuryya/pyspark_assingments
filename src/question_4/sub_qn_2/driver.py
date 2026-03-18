from sub_qn_1.util import get_spark, read_json_dynamic
from util import flatten_employee_df


def main():
    spark = get_spark("q4_sub_2")
    source_df = read_json_dynamic(spark, "src/question_4/input/employee_nested.json")
    flatten_employee_df(source_df).show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
