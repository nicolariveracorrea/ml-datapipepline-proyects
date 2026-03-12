import pandas as pd

def extract_data(file_path):
    try:
        # Especificar que el separador es punto y coma (;)
        df = pd.read_csv(file_path, sep=';')
        
        # Limpiar los nombres de las columnas (quitar caracteres extraños)
        df.columns = df.columns.str.strip().str.replace("'", "").str.replace(":", "")
        
        print(f"Archivo cargado exitosamente: {file_path}")
        print(f"Filas: {len(df)}, Columnas: {len(df.columns)}")
        print("\nNombres de columnas limpiados:")
        for col in df.columns:
            print(f"  - '{col}'")
        
        return df
    except Exception as e:
        print(f"X Error al cargar el archivo: {e}")
        raise e