from pyspark.sql.functions import col


def add_bonus(employee_df):
    return employee_df.withColumn("bonus", col("salary") * 2)
