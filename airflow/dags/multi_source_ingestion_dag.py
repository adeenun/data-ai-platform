import json
import logging
from datetime import datetime, timedelta
from typing import Any, Dict, List

import requests
from airflow import DAG
from airflow.operators.python import PythonOperator

# ==========================================
# Configuration & Setup
# ==========================================
logger = logging.getLogger(__name__)

DEFAULT_ARGS = {
    "owner": "data_engineer",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 3,
    "retry_delay": timedelta(minutes=5),
}


# ==========================================
# Python Callables for Tasks
# ==========================================
def extract_api_data(**kwargs: Any) -> str:
    """
    Extracts data from a public API.
    Demonstrates idempotency by overwriting the output file.
    
    Returns:
        str: Status message of the extraction.
    """
    api_url = "https://jsonplaceholder.typicode.com/posts"
    try:
        logger.info(f"Fetching data from API: {api_url}")
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        
        data: List[Dict[str, Any]] = response.json()
        
        # Save to a local file (in a real scenario, write to MinIO/S3)
        output_path = "/tmp/api_data_extract.json"
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
        logger.info(f"Successfully extracted {len(data)} records to {output_path}")
        return f"Success: Data written to {output_path}"
        
    except requests.exceptions.RequestException as e:
        logger.error(f"Failed to fetch data from API: {e}")
        raise


def extract_csv_data(**kwargs: Any) -> str:
    """
    Simulates extracting data from a CSV source.
    """
    logger.info("Starting CSV data extraction simulation...")
    # In a real scenario, this would read from a local mount, SFTP, or GCS
    dummy_csv_content = "id,name,value\n1,Test A,100\n2,Test B,200"
    
    output_path = "/tmp/csv_data_extract.csv"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(dummy_csv_content)
        
    logger.info(f"Successfully extracted CSV data to {output_path}")
    return f"Success: CSV written to {output_path}"


def scrape_web_data(**kwargs: Any) -> str:
    """
    Simulates web scraping to extract data.
    """
    logger.info("Starting Web Scraping simulation...")
    # In a real scenario, you'd use BeautifulSoup here
    dummy_scraped_data = {"title": "Dummy Page", "links": 15}
    
    output_path = "/tmp/scraped_data.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(dummy_scraped_data, f)
        
    logger.info("Successfully scraped web data")
    return f"Success: Scraped data written to {output_path}"


# ==========================================
# DAG Definition
# ==========================================
with DAG(
    dag_id="multi_source_ingestion_pipeline",
    default_args=DEFAULT_ARGS,
    description="An idempotent DAG to extract data from API, CSV, and Web",
    schedule_interval="0 2 * * *",  # Run daily at 2 AM
    start_date=datetime(2023, 1, 1),
    catchup=False,
    tags=["ingestion", "template"],
) as dag:

    # Task 1: API Ingestion
    task_extract_api = PythonOperator(
        task_id="extract_api_data",
        python_callable=extract_api_data,
        provide_context=True,
    )

    # Task 2: CSV Ingestion
    task_extract_csv = PythonOperator(
        task_id="extract_csv_data",
        python_callable=extract_csv_data,
        provide_context=True,
    )

    # Task 3: Web Scraping
    task_scrape_web = PythonOperator(
        task_id="scrape_web_data",
        python_callable=scrape_web_data,
        provide_context=True,
    )

    # Define task dependencies (run in parallel)
    [task_extract_api, task_extract_csv, task_scrape_web]
