# Databricks notebook source
# Databricks notebook source
"""
Example Databricks ETL Pipeline

This notebook demonstrates a typical ETL workflow:
1. Read data from source
2. Transform data
3. Write to Delta Lake
"""

# MAGIC %md
# MAGIC # ETL Pipeline: Sales Data Processing
# MAGIC 
# MAGIC This notebook processes sales data from CSV files and loads into Delta Lake

# COMMAND ----------

# Read source data
source_path = "/mnt/sales-data/raw/sales_2024.csv"
df = spark.read.format("csv").option("header", "true").load(source_path)

# COMMAND ----------

# Transform data
from pyspark.sql.functions import col, to_date, sum, when

transformed_df = df \
    .withColumn("sale_date", to_date(col("date"), "yyyy-MM-dd")) \
    .withColumn("amount", col("amount").cast("double")) \
    .withColumn("category", 
                when(col("amount") > 1000, "High Value")
                .when(col("amount") > 500, "Medium Value")
                .otherwise("Low Value")) \
    .groupBy("category", "sale_date") \
    .agg(sum("amount").alias("total_amount")) \
    .orderBy("sale_date", "category")

# COMMAND ----------

# Write to Delta Lake
output_path = "/mnt/sales-data/processed/sales_aggregated"
transformed_df.write \
    .format("delta") \
    .mode("overwrite") \
    .option("mergeSchema", "true") \
    .save(output_path)

# COMMAND ----------

# Verify output
result_df = spark.read.format("delta").load(output_path)
display(result_df)

