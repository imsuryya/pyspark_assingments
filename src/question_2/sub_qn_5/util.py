from pyspark.sql.functions import col, udf
from pyspark.sql.types import StringType


def mask_card_number(value):
    return "*" * 12 + value[-4:]


mask_card_number_udf = udf(mask_card_number, StringType())


def mask_df(df):
    return df.withColumn("masked_card_number", mask_card_number_udf(col("card_number"))).select("card_number", "masked_card_number")
