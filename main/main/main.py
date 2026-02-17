from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("TestApp") \
    .config("spark.driver.host", "127.0.0.1") \
    .getOrCreate()

spark.range(5).show()
