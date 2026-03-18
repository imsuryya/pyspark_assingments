def dynamic_joins(employee_df, department_df):
    join_mapping = {
        "inner": "inner",
        "left": "left",
        "right": "right",
    }

    output = {}
    for join_name, join_type in join_mapping.items():
        output[join_name] = employee_df.join(
            department_df,
            employee_df.department == department_df.dept_id,
            join_type,
        )

    return output
