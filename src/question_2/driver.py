from src.question_2.sub_qn_1.util import get_credit_card_dfs, get_spark
from src.question_2.sub_qn_2.util import num_part
from src.question_2.sub_qn_3.util import increase
from src.question_2.sub_qn_4.util import decrease
from src.question_2.sub_qn_5.util import mask_df


def main():
    spark = get_spark("question_2")

    credit_card_df, credit_card_df_rdd, credit_card_df_json = get_credit_card_dfs(spark)

    print("credit_card_df created using createDataFrame")
    credit_card_df.show(truncate=False)

    print("credit_card_df created using rdd.toDF")
    credit_card_df_rdd.show(truncate=False)

    print("credit_card_df created using spark.read.json")
    credit_card_df_json.show(truncate=False)

    original_partitions = num_part(credit_card_df)
    print("original partitions")
    print(original_partitions)

    increased_df = increase(credit_card_df)
    print("partitions after increasing to 5")
    print(num_part(increased_df))

    decreased_df = decrease(increased_df, original_partitions)
    print("partitions after decreasing to original")
    print(num_part(decreased_df))

    print("masked output")
    mask_df(credit_card_df).show(truncate=False)

    spark.stop()


if __name__ == "__main__":
    main()
