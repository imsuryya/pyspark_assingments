from pyspark.sql.functions import col, count, current_date, date_sub, to_timestamp


def last_7_days(df):
    ts_df = df.withColumn("time_stamp", to_timestamp(col("time_stamp")))
    return ts_df.filter(col("time_stamp") >= date_sub(current_date(), 7)).groupBy("user_id").agg(count("*").alias("actions"))
