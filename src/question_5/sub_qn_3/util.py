from pyspark.sql.functions import col, lower


def employee_names_start_with_m(employee_df, department_df):
    joined_df = employee_df.join(department_df, employee_df.department == department_df.dept_id, "inner")
    return joined_df.filter(lower(col("employee_name")).startswith("m")).select("employee_name", "dept_name")
