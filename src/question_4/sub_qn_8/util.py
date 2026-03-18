from pyspark.sql.functions import dayofmonth, month, year


def add_partitions(df):
    return df.withColumn("year", year("load_date")).withColumn("month", month("load_date")).withColumn("day", dayofmonth("load_date"))
