import pandas as pd

def transform_data(df):
    print("="*50)
    print("COLUMNAS ENCONTRADAS EN EL CSV:")
    print("="*50)
    for i, col in enumerate(df.columns.tolist()):
        print(f"{i+1}. '{col}'")
    print("="*50)
    
    
    print("\nPRIMERAS 3 FILAS DE DATOS:")
    print(df.head(3))
    print("="*50)
    
    
    column_mapping = {
        'First Name': 'First Name',
        'Last Name': 'Last Name',
        'Email': 'Email',
        'Application Date': 'Application Date',
        'Country': 'Country',
        'YOE': 'yoe',  
        'Seniority': 'Seniority',
        'Technology': 'Technology',
        'Code Challenge Score': 'Code Challenge Score',
        'Technical Interview Score': 'Technical Interview Score'
    }
    
    
    df.rename(columns={
        'YOE': 'yoe'  
    }, inplace=True)
    
    
    required_columns = ['Application Date', 'Country', 'yoe', 'Seniority', 
                       'Technology', 'Code Challenge Score', 'Technical Interview Score']
    
    for col in required_columns:
        if col not in df.columns:
            print(f"✗ ERROR: No se encontró la columna '{col}'")
            print(f"Columnas disponibles: {df.columns.tolist()}")
            raise KeyError(f"No se encontró la columna '{col}'")
    
    
    df["Application Date"] = pd.to_datetime(df["Application Date"])
    print("✓ Columna 'Application Date' convertida a datetime")
    
    
    dim_country = df[['Country']].drop_duplicates().reset_index(drop=True)
    dim_country['country_key'] = dim_country.index + 1
    print(f"✓ Dimensión país creada con {len(dim_country)} registros")
    
    
    dim_seniority = df[['Seniority']].drop_duplicates().reset_index(drop=True)
    dim_seniority['seniority_key'] = dim_seniority.index + 1
    print(f"✓ Dimensión seniority creada con {len(dim_seniority)} registros")
    
    
    dim_technology = df[['Technology']].drop_duplicates().reset_index(drop=True)
    dim_technology['technology_key'] = dim_technology.index + 1
    print(f"✓ Dimensión tecnología creada con {len(dim_technology)} registros")
    
    
    dim_date = df[['Application Date']].drop_duplicates().reset_index(drop=True)
    dim_date['date_key'] = dim_date.index + 1
    dim_date['year'] = dim_date['Application Date'].dt.year
    dim_date['month'] = dim_date['Application Date'].dt.month
    dim_date['day'] = dim_date['Application Date'].dt.day
    dim_date['quarter'] = dim_date['Application Date'].dt.quarter
    print(f"✓ Dimensión fecha creada con {len(dim_date)} registros")
    
   
    df['hired'] = ((df['Code Challenge Score'] >= 7) & 
                   (df['Technical Interview Score'] >= 7)).astype(int)
    print("✓ Regla de negocio 'hired' aplicada")
    
    
    df = df.merge(dim_country, on="Country")
    df = df.merge(dim_seniority, on="Seniority")
    df = df.merge(dim_technology, on="Technology")
    df = df.merge(dim_date, on="Application Date")
    print("✓ Merges con dimensiones completados")
    
    
    fact = df[['date_key', 'country_key', 'seniority_key', 'technology_key', 
               'yoe', 'Code Challenge Score', 'Technical Interview Score', 'hired']].copy()
    print(f"✓ Tabla de hechos creada con {len(fact)} registros")
    
    
    dimensions = {
        'dim_country': dim_country,
        'dim_seniority': dim_seniority,
        'dim_technology': dim_technology,
        'dim_date': dim_date
    }
    
    print("="*50)
    print("TRANSFORMACIÓN COMPLETADA EXITOSAMENTE")
    print("="*50)
    
    return dimensions, fact