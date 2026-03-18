def count_analysis(source_df, flattened_df):
    source_count = source_df.count()
    flattened_count = flattened_df.count()
    difference = flattened_count - source_count

    reason = (
        "Flattened count is higher because arrays are exploded into multiple rows. "
        "When multiple array columns are exploded in the same row, Spark creates a row-per-combination pattern, "
        "which increases record count."
    )

    return source_count, flattened_count, difference, reason
