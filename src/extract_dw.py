import sqlite3
import pandas as pd

"""Utility for exporting tables from the data warehouse (dw.db) to CSV files."""

def export_table(table_name: str, output_path: str):
    """Read a table from dw.db and write it to a CSV file.

    Parameters
    ----------
    table_name : str
        Name of the table in the DW (e.g. 'fact_applications').
    output_path : str
        Path of the CSV file to create.
    """
    conn = sqlite3.connect('dw.db')
    try:
        df = pd.read_sql_query(f"SELECT * FROM {table_name};", conn)
        df.to_csv(output_path, index=False)
        print(f"Exported '{table_name}' to '{output_path}' ({len(df)} rows)")
    finally:
        conn.close()


def main():
    # example usage: export all dimension tables and fact table
    tables = ['dim_country', 'dim_seniority', 'dim_technology', 'dim_date', 'fact_applications']
    for tbl in tables:
        export_table(tbl, f"../Data/procesos/{tbl}.csv")


if __name__ == '__main__':
    main()
