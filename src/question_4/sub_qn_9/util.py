def _build_replace_where(partitions):
    clauses = []
    for partition in partitions:
        clauses.append(
            f"(year = {partition['year']} AND month = {partition['month']} AND day = {partition['day']})"
        )
    return " OR ".join(clauses)


def write_to_employee_table(df, database="employee", table_name="employee_details"):
    full_table_name = f"{database}.{table_name}"
    df.sparkSession.sql(f"CREATE DATABASE IF NOT EXISTS {database}")

    partition_values = [row.asDict() for row in df.select("year", "month", "day").distinct().collect()]
    replace_where = _build_replace_where(partition_values)

    (
        df.write.mode("overwrite")
        .format("json")
        .partitionBy("year", "month", "day")
        .option("replaceWhere", replace_where)
        .saveAsTable(full_table_name)
    )

    return full_table_name, replace_where
