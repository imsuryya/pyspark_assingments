from pyspark.sql.functions import col


def filter_by_id(df, employee_id="0001"):
    return df.filter(col("id") == employee_id)
