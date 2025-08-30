import glob
import os
from google.cloud import bigquery
from google.cloud.bigquery import LoadJobConfig, SourceFormat

project_id = "smooth-tesla-400908"
dataset_id = "data_projects"
table_id = "customer_data_stg"
full_table_id = f"{project_id}.{dataset_id}.{table_id}"

# Example: load all files that start with 'cleansed_video_data' and end with '.csv'
file_pattern = r"SCD-GCP-Cloud\data\sample_customers_scd_*.csv"

def file_ingestion():
    job_config = LoadJobConfig(
        source_format=SourceFormat.CSV,
        skip_leading_rows=1,
        autodetect=True,
        write_disposition="WRITE_APPEND"   # keep appending to the same table
    )
    client = bigquery.Client(project=project_id)

    for file_path in glob.glob(file_pattern):
        print(f"Loading file: {file_path}")
        with open(file_path, "rb") as source:
            load_job = client.load_table_from_file(source, full_table_id, job_config=job_config)
        load_job.result()  # wait for completion
        print(f"✅ Successfully loaded {os.path.basename(file_path)}")

if __name__ == "__main__":
    file_ingestion()
