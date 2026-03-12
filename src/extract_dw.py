from google.cloud import bigquery
import os

"""Utility for exporting tables from BigQuery data warehouse to CSV files."""

def export_table(table_name: str, output_path: str):
    """Read a table from BigQuery and write it to a CSV file.

    Parameters
    ----------
    table_name : str
        Name of the table in BigQuery (e.g. 'fact_applications').
    output_path : str
        Path of the CSV file to create.
    """
    project_id = os.getenv("GCP_PROJECT_ID", "your-project-id")
    dataset_id = "recruitment_dw"
    
    client = bigquery.Client(project=project_id)
    table_id = f"{project_id}.{dataset_id}.{table_name}"
    
    query = f"SELECT * FROM `{table_id}`"
    df = client.query(query).to_pandas()
    df.to_csv(output_path, index=False)
    print(f"Exported '{table_name}' to '{output_path}' ({len(df)} rows)")


def main():
    """Export all dimension tables and fact table to CSV."""
    tables = ['dim_country', 'dim_seniority', 'dim_technology', 'dim_date', 'fact_applications']
    for tbl in tables:
        export_table(tbl, f"../Data/procesos/{tbl}.csv")


if __name__ == '__main__':
    main()
