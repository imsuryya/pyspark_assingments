import re


def camel_to_snake(name):
    with_underscores = re.sub(r"(?<!^)(?=[A-Z])", "_", name)
    return with_underscores.lower()


def rename_columns_to_snake_case(df):
    renamed_columns = [camel_to_snake(col_name) for col_name in df.columns]
    return df.toDF(*renamed_columns)
