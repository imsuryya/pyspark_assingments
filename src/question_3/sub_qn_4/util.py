from pyspark.sql.functions import col, to_date


def add_login_date(df):
    return df.withColumn("login_date", to_date(col("time_stamp")))
