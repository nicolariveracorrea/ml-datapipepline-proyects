from google.cloud import bigquery
import os

def load_data(dimensions, fact):
    """Load dimensions and fact table into Google BigQuery.
    
    Requires GOOGLE_APPLICATION_CREDENTIALS environment variable
    pointing to your GCP service account JSON file.
    """
    
    project_id = os.getenv("GCP_PROJECT_ID", "your-project-id")
    dataset_id = "recruitment_dw"
    
    client = bigquery.Client(project=project_id)
    
    # Optional: create dataset if it doesn't exist
    dataset = bigquery.Dataset(f"{project_id}.{dataset_id}")
    dataset.location = "US"
    try:
        client.create_dataset(dataset, exists_ok=True)
        print(f"✓ Dataset {dataset_id} ready")
    except Exception as e:
        print(f"Dataset creation: {e}")
    
    # Load dimensions
    for table_name, df in dimensions.items():
        table_id = f"{project_id}.{dataset_id}.{table_name}"
        job_config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
        client.load_table_from_dataframe(df, table_id, job_config=job_config).result()
        print(f"✓ Loaded {table_name} ({len(df)} rows)")
    
    # Load fact table
    table_id = f"{project_id}.{dataset_id}.fact_applications"
    job_config = bigquery.LoadJobConfig(write_disposition="WRITE_TRUNCATE")
    client.load_table_from_dataframe(fact, table_id, job_config=job_config).result()
    print(f"✓ Loaded fact_applications ({len(fact)} rows)")
    
    print("Data loaded into BigQuery Data Warehouse successfully")
