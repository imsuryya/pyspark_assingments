from pyspark.sql.functions import explode, explode_outer, posexplode


def compare_explode_functions(df):
    explode_df = df.select("id", explode("contacts").alias("contact"))
    explode_outer_df = df.select("id", explode_outer("contacts").alias("contact"))
    posexplode_df = df.select("id", posexplode("contacts").alias("position", "contact"))

    return explode_df, explode_outer_df, posexplode_df
