from pyspark.sql.functions import col


def replace_state_with_country_name(employee_df, country_df):
    joined_df = employee_df.join(country_df, employee_df.State == country_df.country_code, "left")

    return joined_df.select(
        col("employee_id"),
        col("employee_name"),
        col("department"),
        col("country_name").alias("State"),
        col("salary"),
        col("Age"),
    )
