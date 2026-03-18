from util import get_spark, read_json_dynamic


def main():
    spark = get_spark("q4_sub_1")
    source_df = read_json_dynamic(spark, "src/question_4/input/employee_nested.json")
    source_df.show(truncate=False)
    spark.stop()


if __name__ == "__main__":
    main()
