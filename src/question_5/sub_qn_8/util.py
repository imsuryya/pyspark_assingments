from pyspark.sql.functions import current_date


def lowercase_columns_and_add_load_date(df):
    lower_cols = [col_name.lower() for col_name in df.columns]
    return df.toDF(*lower_cols).withColumn("load_date", current_date())
