import argparse
import logging
from typing import Any

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, current_timestamp

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


def create_spark_session(app_name: str) -> SparkSession:
    """
    Creates and configures a SparkSession optimized for limited resources.
    """
    logger.info("Initializing Spark Session...")
    spark = (
        SparkSession.builder.appName(app_name)
        # Optimization for local constrained resources
        .config("spark.sql.shuffle.partitions", "2")
        .config("spark.default.parallelism", "2")
        # In a real environment, configure MinIO S3 credentials here
        # .config("spark.hadoop.fs.s3a.endpoint", "http://minio:9000")
        # .config("spark.hadoop.fs.s3a.access.key", "admin")
        # .config("spark.hadoop.fs.s3a.secret.key", "minio_admin_pass")
        # .config("spark.hadoop.fs.s3a.path.style.access", "true")
        .getOrCreate()
    )
    return spark


def process_data(spark: SparkSession, input_path: str, output_path: str) -> None:
    """
    Reads data, applies basic transformations, and writes output.
    Demonstrates lazy evaluation and idempotency (overwrite mode).
    """
    logger.info(f"Reading data from: {input_path}")
    
    # Generate dummy data if input doesn't exist (for template purposes)
    df = spark.createDataFrame(
        [(1, "Alice", 25), (2, "Bob", 30), (3, "Charlie", 35)],
        schema=["id", "name", "age"]
    )
    
    logger.info("Applying transformations...")
    # Add metadata column
    transformed_df = df.withColumn("processed_at", current_timestamp()) \
                       .filter(col("age") >= 30)

    logger.info(f"Writing transformed data to: {output_path}")
    # Idempotent write: overwrite existing data to ensure repeatability
    transformed_df.write.mode("overwrite").parquet(output_path)
    
    logger.info("Data processing completed successfully.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="PySpark Data Processing Job")
    parser.add_argument("--input", type=str, default="/tmp/raw_data", help="Path to input data")
    parser.add_argument("--output", type=str, default="/tmp/processed_data", help="Path to output data")
    args = parser.add_argument_group()
    args = parser.parse_args()

    spark_session = create_spark_session("DataPlatform_ETL_Job")
    
    try:
        process_data(spark_session, args.input, args.output)
    except Exception as e:
        logger.error(f"Job failed: {e}")
        raise
    finally:
        spark_session.stop()
        logger.info("Spark Session stopped.")
