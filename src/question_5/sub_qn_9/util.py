import os


def write_external_tables(df, database="employee"):
    spark = df.sparkSession
    spark.sql(f"CREATE DATABASE IF NOT EXISTS {database}")

    parquet_path = os.path.abspath(os.path.join("src", "question_5", "output", "employee_details_parquet"))
    csv_path = os.path.abspath(os.path.join("src", "question_5", "output", "employee_details_csv"))

    (
        df.write.mode("overwrite")
        .format("parquet")
        .option("path", parquet_path)
        .saveAsTable(f"{database}.employee_details_parquet")
    )

    (
        df.write.mode("overwrite")
        .format("csv")
        .option("header", True)
        .option("path", csv_path)
        .saveAsTable(f"{database}.employee_details_csv")
    )

    return {
        "parquet_table": f"{database}.employee_details_parquet",
        "parquet_path": parquet_path,
        "csv_table": f"{database}.employee_details_csv",
        "csv_path": csv_path,
    }
