def reorder_employee_columns(employee_df):
    return employee_df.select("employee_id", "employee_name", "salary", "State", "Age", "department")
