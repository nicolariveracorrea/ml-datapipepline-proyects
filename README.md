# ETL Workshop - Recruitment Data Pipeline 🚀

Un pipeline ETL completo para procesamiento, análisis y visualización de datos de candidatos a contratación.

## 📋 Descripción del Proyecto

Este proyecto implementa un proceso ETL (Extract-Transform-Load) que:

- **Extrae** datos de candidatos desde un archivo CSV
- **Transforma** los datos en un modelo dimensional (Star Schema)
- **Carga** los datos procesados en una base de datos SQLite
- **Visualiza** 6 KPIs clave sobre contrataciones

### Datos Procesados

- **50,000 registros** de candidatos
- **10 columnas** originales
- **244 países** únicos
- **24 tecnologías** diferentes
- **7 niveles** de seniority

---

## 📂 Estructura del Proyecto

```
workshop 1 etl/
│
├── src/                          # Código principal del ETL
│   ├── main.py                   # Script ejecutable principal
│   ├── extract.py                # Módulo de extracción de datos
│   ├── transform.py              # Módulo de transformación
│   ├── load.py                   # Módulo de carga a BD
│   ├── kpi_visualizations.py     # Generador de gráficos KPI
│   ├── requirements.txt           # Dependencias Python
│   ├── dw.db                      # Base de datos SQLite ✨
│   ├── kpi1_hires_by_technology.png
│   ├── kpi2_hires_by_year.png
│   ├── kpi3_hires_by_seniority.png
│   ├── kpi4_hires_by_country.png
│   ├── kpi5_hire_rate.png
│   └── kpi6_scores_by_technology.png
│
├── Data/                         # Datos del proyecto
│   ├── raw/
│   │   └── candidates.csv        # Archivo CSV original (50k registros)
│   └── procesos/                 # Datos procesados (si aplica)
│
├── notebooks/                    # Análisis y exploración
│   └── eda.ipynb                 # Jupyter Notebook con EDA
│
├── sql/                          # Consultas SQL
│   ├── create_tables.sql         # Creación de tablas (referencia)
│   └── sql_queries.sql           # Queries analíticas para Power BI
│
├── diagrams/                     # Diagramas y documentación visual
│
└── README.md                     # Este archivo
```

---

## 🛠️ Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes Python)

---

## 📦 Instalación

### 1. Ir al directorio del proyecto
```bash
cd "c:\Users\nicol\OneDrive\Desktop\workshop 1 etl"
```

### 2. Crear entorno virtual (recomendado)
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Instalar dependencias
```bash
cd src
pip install -r requirements.txt
```

**Paquetes instalados:**
- `pandas==2.0.3` - Manipulación de datos
- `numpy==1.24.3` - Computación numérica
- `matplotlib==3.7.2` - Visualización estática
- `seaborn==0.12.2` - Visualización avanzada
- `jupyter==1.0.0` - Notebooks interactivos

---

## 🏃 Cómo Ejecutar

### ✅ Opción 1: Ejecutar el Pipeline ETL Completo
```bash
cd src
python main.py
```

**Salida esperada:**
```
Ruta usada: C:\Users\nicol\OneDrive\Desktop\workshop 1 etl\Data\raw\candidates.csv
Archivo cargado exitosamente: ...
Filas: 50000, Columnas: 10

✓ Columna 'Application Date' convertida a datetime
✓ Dimensión país creada con 244 registros
✓ Dimensión seniority creada con 7 registros
✓ Dimensión tecnología creada con 24 registros
✓ Dimensión fecha creada con 1646 registros
✓ Regla de negocio 'hired' aplicada
✓ Merges con dimensiones completados
✓ Tabla de hechos creada con 50000 registros

Data loaded into DW successfully
ETL process completed successfully.
```

Este script:
1. Lee `Data/raw/candidates.csv`
2. Limpia y valida los datos
3. Crea 4 dimensiones y 1 tabla de hechos
4. Genera `dw.db` (base de datos SQLite)

### ✅ Opción 2: Generar KPIs y Visualizaciones
```bash
cd src
python kpi_visualizations.py
```

**Genera 6 gráficos PNG:**

1. **kpi1_hires_by_technology.png** - Top 10 tecnologías con más contrataciones
2. **kpi2_hires_by_year.png** - Evolución temporal de contrataciones por año
3. **kpi3_hires_by_seniority.png** - Distribución de contrataciones por nivel de seniority
4. **kpi4_hires_by_country.png** - Análisis geográfico (USA, Brazil, Colombia, Ecuador)
5. **kpi5_hire_rate.png** - Tasa global de contratación (%)
6. **kpi6_scores_by_technology.png** - Rendimiento técnico por tecnología

**✨ ESTADO**: Todos los gráficos ya están generados en `src/`

### ✅ Opción 3: Análisis Exploratorio en Jupyter
```bash
jupyter notebook notebooks/eda.ipynb
```

Abre un análisis interactivo con:
- Estadísticas descriptivas
- Distribuciones de variables
- Correlaciones entre features

---

## 📊 Módulos del Proyecto

### `extract.py`
Extrae datos del CSV y realiza validaciones iniciales.

```python
df = extract_data("Data/raw/candidates.csv")
```

**Funciones:**
- `extract_data(file_path)` - Lee CSV con separador `;` y limpia nombres de columnas

### `transform.py`
Transforma datos a modelo dimensional (Star Schema).

**Dimensiones creadas:**
- `dim_country` - 244 registros
- `dim_seniority` - 7 registros (Junior, Mid, Senior, Lead, Manager, Director, Executive)
- `dim_technology` - 24 registros (Python, Java, C++, etc.)
- `dim_date` - 1,646 registros (con year, month, day, quarter)

**Tabla de Hechos:**
- `fact_applications` - 50,000 registros

**Regla de Negocio:**
```python
hired = (Code Challenge Score >= 7) AND (Technical Interview Score >= 7)
```

### `load.py`
Carga dimensiones y tabla de hechos en SQLite.

```python
load_data(dimensions, fact)
```

**Base de datos generada:** `dw.db`

### `kpi_visualizations.py`
Genera 6 gráficos analíticos desde queries SQL contra `dw.db`.

---

## 📈 KPIs Implementados

| # | KPI | Descripción |
|---|-----|-------------|
| 1 | **Top Tecnologías** | Top 10 tecnologías con más contrataciones |
| 2 | **Evolución Anual** | Contrataciones por año (2020-2024) |
| 3 | **Distribución Seniority** | % de contrataciones por nivel de experiencia |
| 4 | **Análisis Geográfico** | Contrataciones en USA, Brazil, Colombia, Ecuador |
| 5 | **Tasa Global** | % total de candidatos contratados |
| 6 | **Rendimiento Técnico** | Scores promedio y tasa de éxito por tecnología |

---

## 🗄️ Esquema de Base de Datos

### Diagrama Lógico (Star Schema)

```
                    dim_date
                       │
                       │
dim_country ──────┬─ fact_applications ─┬─── dim_seniority
                  │                     │
                  └─────────────────────┴─── dim_technology
```

El archivo `diagrams/star_schema.png` debería contener este mismo esquema en formato gráfico (por ejemplo un diagrama hecho en draw.io, Lucidchart o cualquier editor de imágenes). Puedes reemplazarlo por una imagen más bonita que represente el "star schema" de la base de datos.

Si prefieres generar el diagrama con texto, aquí tienes un ejemplo en **Mermaid** que puedes renderizar en Markdown compatible:

```mermaid
flowchart LR
    dim_country --> fact_applications
    dim_seniority --> fact_applications
    dim_technology --> fact_applications
    dim_date --> fact_applications
```

``` 

### Tablas Dimensionales

**dim_country**
```sql
country_key INTEGER PRIMARY KEY
Country VARCHAR
```

**dim_seniority**
```sql
seniority_key INTEGER PRIMARY KEY
Seniority VARCHAR
```

**dim_technology**
```sql
technology_key INTEGER PRIMARY KEY
Technology VARCHAR
```

**dim_date**
```sql
date_key INTEGER PRIMARY KEY
Application Date DATETIME
year INTEGER
month INTEGER
day INTEGER
quarter INTEGER
```

### Tabla de Hechos

**fact_applications (50,000 registros)**
```sql
date_key INTEGER (FK → dim_date)
country_key INTEGER (FK → dim_country)
seniority_key INTEGER (FK → dim_seniority)
technology_key INTEGER (FK → dim_technology)
yoe INTEGER (Years of Experience)
Code Challenge Score INTEGER (0-10)
Technical Interview Score INTEGER (0-10)
hired INTEGER (0=Not Hired, 1=Hired)
```

---

## 🔍 Queries SQL Analíticas

Ubicación: `sql/sql_queries.sql`

Ejemplo - Top tecnologías:
```sql
SELECT 
    t.Technology,
    COUNT(*) as total_hires
FROM fact_applications f
JOIN dim_technology t ON f.technology_key = t.technology_key
WHERE f.hired = 1
GROUP BY t.Technology
ORDER BY total_hires DESC
LIMIT 10;
```

Ejecutar todas las queries:
```bash
sqlite3 dw.db < sql/sql_queries.sql
```

---

## 📝 Notebooks Jupyter

### `notebooks/eda.ipynb` ✨

Análisis exploratorio interactivo con:
- Carga y validación de datos
- Estadísticas descriptivas (media, mediana, distribución)
- Distribuciones de variables
- Análisis de correlaciones
- Visualizaciones interactivas

**Ejecutar:**
```bash
cd notebooks
jupyter notebook eda.ipynb
```

---

## ⚙️ Tecnologías Utilizadas

| Herramienta | Versión | Propósito |
|-----------|---------|----------|
| Python | 3.11+ | Lenguaje principal |
| Pandas | 2.0.3 | Manipulación y transformación de datos |
| NumPy | 1.24.3 | Operaciones numéricas |
| SQLite | 3.x | Base de datos relacional |
| Matplotlib | 3.7.2 | Gráficos estáticos |
| Seaborn | 0.12.2 | Visualizaciones estadísticas |
| Jupyter | 1.0.0 | Notebooks interactivos |

---

## ✅ Estado del Proyecto

### Completado

- ✅ Extracción de datos (50,000 registros)
- ✅ Transformación a Star Schema
- ✅ Carga en SQLite
- ✅ Base de datos `dw.db` poblada (5 tablas)
- ✅ 6 KPIs generados como gráficos PNG
- ✅ Queries SQL analíticas
- ✅ Notebook EDA funcional
- ✅ Documentación completa (README.md)

### Archivos Generados

```
src/
├── dw.db                              # Base de datos SQLite
├── kpi1_hires_by_technology.png       # ✅ Listo
├── kpi2_hires_by_year.png             # ✅ Listo
├── kpi3_hires_by_seniority.png        # ✅ Listo
├── kpi4_hires_by_country.png          # ✅ Listo
├── kpi5_hire_rate.png                 # ✅ Listo
└── kpi6_scores_by_technology.png      # ✅ Listo
```

---

## 📋 Paso a Paso para Presentación

```bash
# 1. Instalar dependencias (primera vez)
cd src
pip install -r requirements.txt

# 2. Ejecutar el ETL
python main.py

# 3. Generar visualizaciones
python kpi_visualizations.py

# 4. Abrir análisis EDA
jupyter notebook ../notebooks/eda.ipynb

# 5. Ver los gráficos generados
# Abre los archivos PNG en src/
```

---

## 🐛 Solución de Problemas

### ❌ Error: "ModuleNotFoundError: No module named 'pandas'"
```bash
pip install -r requirements.txt
```

### ❌ Error: "No such table: fact_applications"
Asegúrate de ejecutar `python main.py` primero para crear la BD.

### ❌ Error de rutas en Windows
```bash
cd "c:\Users\nicol\OneDrive\Desktop\workshop 1 etl\src"
```

### ❌ Los gráficos no se generan
```bash
# Verifica que dw.db exista
python main.py

# Luego genera los gráficos
python kpi_visualizations.py
```

---

## 📞 Soporte

Revisa en este orden:
1. Los logs en la consola (especialmente después de `main.py`)
2. Esta sección "Solución de Problemas"
3. El archivo `sql/sql_queries.sql` para validar datos en la BD

---

## 📊 Resumen de Resultados

| Métrica | Valor |
|---------|-------|
| Total de Registros | 50,000 |
| Países únicos | 244 |
| Tecnologías | 24 |
| Niveles de Seniority | 7 |
| Tasa de Contratación | ~39% |
| Tablas en BD | 5 (4 dimensiones + 1 de hechos) |
| KPIs Visualizados | 6 gráficos |

---

## ✨ ¡PROYECTO LISTO PARA PRESENTAR! 🎉

Todos los componentes están funcionales y los gráficos ya están generados en `src/`.

Presenta:
1. El README.md (este documento)
2. Los 6 gráficos PNG en `src/`
3. La base de datos `src/dw.db`
4. El código fuente en `src/`
5. El Notebook EDA en `notebooks/eda.ipynb`

---

**Autor**: Workshop ETL  
**Fecha**: Febrero 2026
