"""Example Spark entry point for a Databricks job."""

from pyspark.sql import SparkSession


def main() -> None:
    spark = SparkSession.builder.getOrCreate()
    sample = spark.createDataFrame(
        [(1, "hello databricks"), (2, "project scaffold")],
        schema="id INT, message STRING",
    )
    sample.show(truncate=False)


if __name__ == "__main__":
    main()
