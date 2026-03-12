from google.cloud import bigquery
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

def connect_to_bq():
    """Connect to Google BigQuery"""
    project_id = os.getenv("GCP_PROJECT_ID", "your-project-id")
    return bigquery.Client(project=project_id), project_id

def kpi_1_hires_by_technology(client, project_id):
    """Chart 1: Hires by Technology"""
    query = f"""
    SELECT 
        t.Technology,
        COUNT(*) as total_hires
    FROM `{project_id}.recruitment_dw.fact_applications` f
    JOIN `{project_id}.recruitment_dw.dim_technology` t ON f.technology_key = t.technology_key
    WHERE f.hired = 1
    GROUP BY t.Technology
    ORDER BY total_hires DESC
    LIMIT 10
    """
    
    df = client.query(query).to_pandas()
    
    plt.figure(figsize=(12, 6))
    bars = plt.bar(range(len(df)), df['total_hires'])
    plt.xticks(range(len(df)), df['Technology'], rotation=45, ha='right')
    plt.title('Top 10 Technologies with Most Hires', fontsize=16, fontweight='bold')
    plt.xlabel('Technology')
    plt.ylabel('Number of Hires')
    
    for i, (bar, val) in enumerate(zip(bars, df['total_hires'])):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
                str(val), ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('kpi1_hires_by_technology.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return df

def kpi_2_hires_by_year(client, project_id):
    """Chart 2: Hires by Year"""
    query = f"""
    SELECT 
        d.year,
        COUNT(*) as total_hires
    FROM `{project_id}.recruitment_dw.fact_applications` f
    JOIN `{project_id}.recruitment_dw.dim_date` d ON f.date_key = d.date_key
    WHERE f.hired = 1
    GROUP BY d.year
    ORDER BY d.year
    """
    
    df = client.query(query).to_pandas()
    
    plt.figure(figsize=(10, 6))
    plt.plot(df['year'], df['total_hires'], marker='o', linewidth=2, markersize=8)
    plt.title('Hiring Trends Over Years', fontsize=16, fontweight='bold')
    plt.xlabel('Year')
    plt.ylabel('Number of Hires')
    plt.grid(True, alpha=0.3)
    
    for x, y in zip(df['year'], df['total_hires']):
        plt.text(x, y + 0.5, str(y), ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig('kpi2_hires_by_year.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return df

def kpi_3_hires_by_seniority(client, project_id):
    """Chart 3: Hires by Seniority"""
    query = f"""
    SELECT 
        s.Seniority,
        COUNT(*) as total_hires
    FROM `{project_id}.recruitment_dw.fact_applications` f
    JOIN `{project_id}.recruitment_dw.dim_seniority` s ON f.seniority_key = s.seniority_key
    WHERE f.hired = 1
    GROUP BY s.Seniority
    ORDER BY total_hires DESC
    """
    
    df = client.query(query).to_pandas()
    
    plt.figure(figsize=(10, 6))
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7', '#D4A5A5', '#9B59B6']
    plt.pie(df['total_hires'], labels=df['Seniority'], autopct='%1.1f%%', 
            colors=colors[:len(df)], startangle=90)
    plt.title('Distribution of Hires by Seniority Level', fontsize=16, fontweight='bold')
    plt.axis('equal')
    
    plt.tight_layout()
    plt.savefig('kpi3_hires_by_seniority.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return df

def kpi_4_hires_by_country_years(client, project_id):
    """Chart 4: Hires by Country Over Years"""
    query = f"""
    SELECT 
        c.Country,
        d.year,
        COUNT(*) as hires_per_year
    FROM `{project_id}.recruitment_dw.fact_applications` f
    JOIN `{project_id}.recruitment_dw.dim_country` c ON f.country_key = c.country_key
    JOIN `{project_id}.recruitment_dw.dim_date` d ON f.date_key = d.date_key
    WHERE f.hired = 1 
      AND c.Country IN ('USA', 'Brazil', 'Colombia', 'Ecuador')
    GROUP BY c.Country, d.year
    ORDER BY c.Country, d.year
    """
    
    df = client.query(query).to_pandas()
    
    plt.figure(figsize=(12, 6))
    
    for country in df['Country'].unique():
        country_data = df[df['Country'] == country]
        plt.plot(country_data['year'], country_data['hires_per_year'], 
                marker='o', linewidth=2, label=country)
    
    plt.title('Hires by Country (2020-2024)', fontsize=16, fontweight='bold')
    plt.xlabel('Year')
    plt.ylabel('Number of Hires')
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('kpi4_hires_by_country.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return df

def kpi_5_hire_rate(client, project_id):
    """Chart 5: Global Hire Rate"""
    query = f"""
    SELECT 
        ROUND(SUM(CAST(hired AS INT64)) * 100.0 / COUNT(*), 2) as hire_rate_percentage
    FROM `{project_id}.recruitment_dw.fact_applications`
    """
    
    hire_rate = client.query(query).to_pandas().iloc[0, 0]
    
    labels = ['Hired', 'Not Hired']
    query_detailed = f"""
    SELECT 
        SUM(CAST(hired AS INT64)) as hired,
        COUNT(*) - SUM(CAST(hired AS INT64)) as not_hired
    FROM `{project_id}.recruitment_dw.fact_applications`
    """
    
    df_detailed = client.query(query_detailed).to_pandas()
    values = [df_detailed['hired'].iloc[0], df_detailed['not_hired'].iloc[0]]
    
    plt.figure(figsize=(8, 8))
    colors = ['#2ECC71', '#E74C3C']
    plt.pie(values, labels=labels, autopct='%1.1f%%', colors=colors, startangle=90)
    plt.title(f'Global Hire Rate: {hire_rate}%', fontsize=16, fontweight='bold')
    plt.axis('equal')
    
    plt.tight_layout()
    plt.savefig('kpi5_hire_rate.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return hire_rate

def kpi_6_scores_by_technology(client, project_id):
    """Chart 6: Average Scores by Technology"""
    query = f"""
    SELECT 
        t.Technology,
        ROUND(AVG(f.`Code Challenge Score`), 2) as avg_code_score,
        ROUND(AVG(f.`Technical Interview Score`), 2) as avg_technical_score,
        COUNT(*) as total_applications,
        SUM(CAST(f.hired AS INT64)) as total_hires,
        ROUND(SUM(CAST(f.hired AS INT64)) * 100.0 / COUNT(*), 2) as success_rate
    FROM `{project_id}.recruitment_dw.fact_applications` f
    JOIN `{project_id}.recruitment_dw.dim_technology` t ON f.technology_key = t.technology_key
    GROUP BY t.Technology
    ORDER BY total_applications DESC
    LIMIT 10
    """
    
    df = client.query(query).to_pandas()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    x = range(len(df))
    width = 0.35
    
    ax1.bar([i - width/2 for i in x], df['avg_code_score'], width, label='Code Challenge', color='#3498DB')
    ax1.bar([i + width/2 for i in x], df['avg_technical_score'], width, label='Technical Interview', color='#E67E22')
    ax1.set_xlabel('Technology')
    ax1.set_ylabel('Average Score')
    ax1.set_title('Average Scores by Technology', fontweight='bold')
    ax1.set_xticks(x)
    ax1.set_xticklabels(df['Technology'], rotation=45, ha='right')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    ax2.bar(df['Technology'], df['success_rate'], color='#27AE60')
    ax2.set_xlabel('Technology')
    ax2.set_ylabel('Success Rate (%)')
    ax2.set_title('Success Rate by Technology', fontweight='bold')
    ax2.set_xticklabels(df['Technology'], rotation=45, ha='right')
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('kpi6_scores_by_technology.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    return df

def generate_all_kpis():
    """Generate all KPIs"""
    client, project_id = connect_to_bq()
    
    print("="*50)
    print("GENERATING ALL KPIs")
    print("="*50)
    
    print("\n1. Hires by Technology")
    df1 = kpi_1_hires_by_technology(client, project_id)
    print(df1.head())
    
    print("\n2. Hires by Year")
    df2 = kpi_2_hires_by_year(client, project_id)
    print(df2)
    
    print("\n3. Hires by Seniority")
    df3 = kpi_3_hires_by_seniority(client, project_id)
    print(df3)
    
    print("\n4. Hires by Country")
    df4 = kpi_4_hires_by_country_years(client, project_id)
    print(df4)
    
    print("\n5. Global Hire Rate")
    rate = kpi_5_hire_rate(client, project_id)
    print(f"Hire rate: {rate}%")
    
    print("\n6. Scores by Technology")
    df6 = kpi_6_scores_by_technology(client, project_id)
    print(df6)
    
    print("\n" + "="*50)
    print("✅ ALL CHARTS HAVE BEEN GENERATED")
    print("📁 PNG files saved to current folder")
    print("="*50)

if __name__ == "__main__":
    generate_all_kpis()
