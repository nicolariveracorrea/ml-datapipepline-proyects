from extract import extract_data
from transform import transform_data
from load import load_data

import os

def main():
    current_dir = os.path.dirname(__file__)
    file_path = os.path.join(current_dir, "..", "Data", "raw", "candidates.csv")
    file_path = os.path.abspath(file_path)

    print("Ruta usada:", file_path)  

    df = extract_data(file_path)

    dimensions, fact = transform_data(df)
    load_data(dimensions, fact)



    print("ETL process completed successfully.")
    print("1 - Extract listo")
    print("2 - Transform listo")
    print("3 - Load listo")


if __name__ == "__main__":
    main()
