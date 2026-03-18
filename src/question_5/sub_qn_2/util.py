from pyspark.sql.functions import avg


def avg_salary_by_department(employee_df):
    return employee_df.groupBy("department").agg(avg("salary").alias("avg_salary"))
