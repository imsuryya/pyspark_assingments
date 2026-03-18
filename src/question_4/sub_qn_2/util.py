from pyspark.sql.functions import col, explode_outer


def flatten_employee_df(df):
    flattened_df = (
        df.withColumn("contact", explode_outer(col("contacts")))
        .withColumn("project", explode_outer(col("projects")))
        .withColumn("task", explode_outer(col("project.tasks")))
        .select(
            col("id"),
            col("employeeDetails.firstName").alias("firstName"),
            col("employeeDetails.lastName").alias("lastName"),
            col("contact.contactType").alias("contactType"),
            col("contact.contactValue").alias("contactValue"),
            col("project.projectName").alias("projectName"),
            col("task").alias("taskName"),
        )
    )

    return flattened_df
