import os
import sys

os.environ['PYSPARK_PYTHON'] = sys.executable
os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable

from pyspark.sql import SparkSession
from pyspark.sql.types import *
from pyspark.sql.functions import from_unixtime, col
from ingestor import HackerNewsIngestor
import configs

def run_job():
    # 1. Initialize Spark
    spark = SparkSession.builder \
        .appName("TechPulse-Ingestion") \
        .config("spark.driver.extraClassPath", configs.driver_path) \
        .getOrCreate()
        
    print("Spark Session Started.")

    ingestor = HackerNewsIngestor()
    data = ingestor.fetch_data(limit=500)

    if not data:
        print("No data fetched.")
        return

    schema = StructType([
        StructField("id", LongType(), True),
        StructField("title", StringType(), True),
        StructField("url", StringType(), True),
        StructField("score", IntegerType(), True),
        StructField("author", StringType(), True),
        StructField("time", LongType(), True),
        StructField("embedding", StringType(), True)
    ])

    df = spark.createDataFrame(data, schema=schema)
    
    df = df.withColumn("publish_date", from_unixtime(col("time"))).fillna({"url":"No URL"}).select("id", "title", "url", "score", "author", "publish_date","embedding")
    
    df.show(5)

    print(f"Writing to {configs.jdbc_hostname}...")
    
    properties = {
        "user": configs.jdbc_username,
        "password": configs.jdbc_password,
        "driver": "org.postgresql.Driver"
    }

    try:
        df.write.jdbc(
            url=configs.jdbc_url, 
            table="hacker_news_stories", 
            mode="overwrite", 
            properties=properties
        )
        print("Data saved to AWS RDS.")
    except Exception as e:
        print("Write Failed:", e)
    
    spark.stop()

if __name__ == "__main__":
    run_job()