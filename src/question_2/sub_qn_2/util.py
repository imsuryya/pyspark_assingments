def num_part(df):
    return df.rdd.getNumPartitions()
