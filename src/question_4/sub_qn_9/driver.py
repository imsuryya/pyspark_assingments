from sub_qn_1.util import get_spark, read_json_dynamic
from sub_qn_2.util import flatten_employee_df
from sub_qn_5.util import filter_by_id
from sub_qn_6.util import rename_columns_to_snake_case
from sub_qn_7.util import add_load_date
from sub_qn_8.util import add_partitions
from util import write_to_employee_table


def main():
    spark = get_spark("q4_sub_9")
    source_df = read_json_dynamic(spark, "src/question_4/input/employee_nested.json")
    flattened_df = flatten_employee_df(source_df)
    filtered_df = filter_by_id(flattened_df, "0001")
    snake_case_df = rename_columns_to_snake_case(filtered_df)
    with_load_date_df = add_load_date(snake_case_df)
    partitioned_df = add_partitions(with_load_date_df)
    print(write_to_employee_table(partitioned_df))
    spark.stop()


if __name__ == "__main__":
    main()
