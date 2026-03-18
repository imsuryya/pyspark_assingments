from src.question_5.sub_qn_1.util import create_input_dfs, get_spark
from src.question_5.sub_qn_2.util import avg_salary_by_department
from src.question_5.sub_qn_3.util import employee_names_start_with_m
from src.question_5.sub_qn_4.util import add_bonus
from src.question_5.sub_qn_5.util import reorder_employee_columns
from src.question_5.sub_qn_6.util import dynamic_joins
from src.question_5.sub_qn_7.util import replace_state_with_country_name
from src.question_5.sub_qn_8.util import lowercase_columns_and_add_load_date
from src.question_5.sub_qn_9.util import write_external_tables


def main():
    spark = get_spark("question_5")

    employee_df, department_df, country_df = create_input_dfs(spark)

    print("employee_df")
    employee_df.show(truncate=False)

    print("department_df")
    department_df.show(truncate=False)

    print("country_df")
    country_df.show(truncate=False)

    print("avg salary by department")
    avg_salary_by_department(employee_df).show(truncate=False)

    print("employees starting with m and their departments")
    employee_names_start_with_m(employee_df, department_df).show(truncate=False)

    bonus_df = add_bonus(employee_df)
    print("employee_df with bonus")
    bonus_df.show(truncate=False)

    reordered_df = reorder_employee_columns(employee_df)
    print("reordered employee_df")
    reordered_df.show(truncate=False)

    joins = dynamic_joins(employee_df, department_df)
    print("inner join")
    joins["inner"].show(truncate=False)
    print("left join")
    joins["left"].show(truncate=False)
    print("right join")
    joins["right"].show(truncate=False)

    employee_with_country_df = replace_state_with_country_name(employee_df, country_df)
    print("employee with country name instead of state")
    employee_with_country_df.show(truncate=False)

    final_df = lowercase_columns_and_add_load_date(employee_with_country_df)
    print("lowercase columns and load_date")
    final_df.show(truncate=False)

    write_result = write_external_tables(final_df)
    print("external tables created")
    print(write_result)

    spark.stop()


if __name__ == "__main__":
    main()
