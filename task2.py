import os, sys
os.environ['PYSPARK_PYTHON'] =sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable


from pyspark.sql import SparkSession

# Spark ni start cheyadam - idhe framework start cheyadam ante
spark = SparkSession.builder.appName("MyFirstSpark").getOrCreate()

# Same orders data Spark lo
data = [("Vijayawada", 15000), ("Hyderabad", 1200), ("Vijayawada", 18000), ("Guntur", 55000), ("Hyderabad", 16000)]
columns = ["city", "sales"]
df = spark.createDataFrame(data, columns)

print("Spark lo City-wise Sales:")
df.groupBy("city").sum("sales").show()

spark.stop()