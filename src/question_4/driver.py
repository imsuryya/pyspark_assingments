import os

from src.question_4.sub_qn_1.util import get_spark, read_json_dynamic
from src.question_4.sub_qn_2.util import flatten_employee_df
from src.question_4.sub_qn_3.util import count_analysis
from src.question_4.sub_qn_4.util import compare_explode_functions
from src.question_4.sub_qn_5.util import filter_by_id
from src.question_4.sub_qn_6.util import rename_columns_to_snake_case
from src.question_4.sub_qn_7.util import add_load_date
from src.question_4.sub_qn_8.util import add_partitions
from src.question_4.sub_qn_9.util import write_to_employee_table


def main():
    spark = get_spark("question_4")

    input_path = os.path.join("src", "question_4", "input", "employee_nested.json")

    source_df = read_json_dynamic(spark, input_path)
    print("source dataframe")
    source_df.show(truncate=False)

    flattened_df = flatten_employee_df(source_df)
    print("flattened dataframe")
    flattened_df.show(truncate=False)

    source_count, flattened_count, difference, reason = count_analysis(source_df, flattened_df)
    print(f"source count: {source_count}")
    print(f"flattened count: {flattened_count}")
    print(f"difference: {difference}")
    print(reason)

    explode_df, explode_outer_df, posexplode_df = compare_explode_functions(source_df)
    print("explode result")
    explode_df.show(truncate=False)
    print("explode_outer result")
    explode_outer_df.show(truncate=False)
    print("posexplode result")
    posexplode_df.show(truncate=False)

    filtered_df = filter_by_id(flattened_df, "0001")
    print("filtered by id = 0001")
    filtered_df.show(truncate=False)

    snake_case_df = rename_columns_to_snake_case(filtered_df)
    print("snake case columns")
    snake_case_df.show(truncate=False)

    with_load_date_df = add_load_date(snake_case_df)
    print("with load_date")
    with_load_date_df.show(truncate=False)

    partitioned_df = add_partitions(with_load_date_df)
    print("with year, month, day")
    partitioned_df.show(truncate=False)

    full_table_name, replace_where = write_to_employee_table(partitioned_df)
    print(f"table written: {full_table_name}")
    print(f"replaceWhere used: {replace_where}")

    spark.stop()


if __name__ == "__main__":
    main()
