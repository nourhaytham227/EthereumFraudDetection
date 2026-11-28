# submit the spark job with the following command:
# spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.13:4.3.0,org.apache.spark:spark-streaming-kafka-0-10_2.13:4.3.0,org.apache.kafka:kafka-clients:3.9.1,org.postgresql:postgresql:42.7.14 consumer.py
from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col, avg, count, desc
from pyspark.sql.types import DoubleType, StructType, StructField, StringType, IntegerType, DoubleType

spark= SparkSession.builder\
    .appName("testdatastream")\
    .config("spark.jars","postgresql-42.7.14.jar")\
    .getOrCreate()
spark.sparkContext.setLogLevel("WARN")


properties={
    "user": "postgres",
    "password": 1811,
    "driver": "org.postgresql.Driver"
}

schema = StructType([
    StructField("Index", IntegerType() ),
    StructField("Address", StringType() ),
    StructField("FLAG", IntegerType() ),
    StructField("Avg min between sent tnx", DoubleType()),
    StructField("Avg min between received tnx", DoubleType()),
    StructField("Time Diff between first and last (Mins)", DoubleType()),
    StructField("Sent tnx", IntegerType() ),
    StructField("Received Tnx", IntegerType() ),
    StructField("Number of Created Contracts", IntegerType() ),
    StructField("Unique Received From Addresses", IntegerType() ),
    StructField("Unique Sent To Addresses", IntegerType() ),
    StructField("min value received", DoubleType() ),
    StructField("max value received", DoubleType() ),
    StructField("avg val received", DoubleType() ),
    StructField("min val sent", DoubleType() ),
    StructField("max val sent", DoubleType() ),
    StructField("avg val sent", DoubleType() ),
    StructField("min value sent to contract", DoubleType() ),
    StructField("max val sent to contract", DoubleType() ),
    StructField("avg value sent to contract", DoubleType() ),
    StructField("total transactions (including tnx to create contract)", IntegerType() ),
    StructField("total Ether sent", DoubleType() ),
    StructField("total ether received", DoubleType() ),
    StructField("total ether sent contracts", DoubleType() ),
    StructField("total ether balance", DoubleType() ), 
    StructField("Total ERC20 tnxs", DoubleType() ),
    StructField("ERC20 total Ether received", DoubleType() ),
    StructField("ERC20 total ether sent", DoubleType() ),
    StructField("ERC20 total Ether sent contract", DoubleType() ),
    StructField("ERC20 uniq sent addr", DoubleType() ),
    StructField("ERC20 uniq rec addr", DoubleType() ),
    StructField("ERC20 uniq sent addr.1", DoubleType() ),
    StructField("ERC20 uniq rec contract addr", DoubleType() ),
    StructField("ERC20 avg time between sent tnx", DoubleType() ),
    StructField("ERC20 avg time between rec tnx", DoubleType() ),
    StructField("ERC20 avg time between rec 2 tnx", DoubleType() ),
    StructField("ERC20 avg time between contract tnx", DoubleType() ),
    StructField("ERC20 min val rec", DoubleType() ),
    StructField("ERC20 max val rec", DoubleType() ),
    StructField("ERC20 avg val rec", DoubleType() ),
    StructField("ERC20 min val sent", DoubleType() ),
    StructField("ERC20 max val sent", DoubleType() ),
    StructField("ERC20 avg val sent", DoubleType() ),
    StructField("ERC20 min val sent contract", DoubleType() ),
    StructField("ERC20 max val sent contract", DoubleType() ),
    StructField("ERC20 avg val sent contract", DoubleType() ),
    StructField("ERC20 uniq sent token name", DoubleType() ),
    StructField("ERC20 uniq rec token name", DoubleType() ),
    StructField("ERC20 most sent token type", StringType() ),
    StructField("ERC20_most_rec_token_type", StringType() ),
])



df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "localhost:9092") \
    .option("subscribe", "transactions") \
    .option("startingOffsets", "earliest") \
    .load()\
    .select(from_json(col("value").cast("string"),schema).alias("data"))\
    .select("data.*")

agg_df = df.groupBy("ERC20 most sent token type").agg(
    count("*").alias("count")
)



def write_batch_records(batch_df, batch_id, table_name):
    record_count = batch_df.count()
    batch_df.write \
        .format("jdbc") \
        .option("url", "jdbc:postgresql://localhost:5432/postgres") \
        .option("dbtable", table_name) \
        .option("user", "postgres") \
        .option("password", "1811") \
        .option("driver", "org.postgresql.Driver") \
        .mode("append") \
        .save()
    print(f"Wrote {record_count} records to {table_name} in batch {batch_id}.")

def write_batch_aggregate(batch_df, batch_id, table_name):
    record_count = batch_df.count()
    batch_df.write \
        .format("jdbc")\
        .option("url", "jdbc:postgresql://localhost:5432/postgres") \
        .option("dbtable", table_name) \
        .option("user", "postgres") \
        .option("password", "1811") \
        .option("driver", "org.postgresql.Driver") \
        .mode("overwrite") \
        .save()
        
    print(f"Wrote {record_count} records to {table_name} in batch {batch_id}.")

query= df.writeStream\
    .outputMode("append")\
    .foreachBatch(lambda df, id: write_batch_records(df, id, "transactions"))\
    .start()

agg_query= agg_df.writeStream\
    .outputMode("complete")\
    .foreachBatch(lambda agg_df, id: write_batch_aggregate(agg_df, id, "token_stats"))\
    .start()

spark.streams.awaitAnyTermination()
