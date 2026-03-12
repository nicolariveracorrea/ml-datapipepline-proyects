
SELECT 
    t.Technology,
    COUNT(*) as total_hires
FROM fact_table f
JOIN dim_technology t ON f.technology_key = t.technology_key
WHERE f.hired = 1
GROUP BY t.Technology
ORDER BY total_hires DESC;

-
SELECT 
    d.year,
    COUNT(*) as total_hires
FROM fact_table f
JOIN dim_date d ON f.date_key = d.date_key
WHERE f.hired = 1
GROUP BY d.year
ORDER BY d.year;


SELECT 
    s.Seniority,
    COUNT(*) as total_hires
FROM fact_table f
JOIN dim_seniority s ON f.seniority_key = s.seniority_key
WHERE f.hired = 1
GROUP BY s.Seniority
ORDER BY total_hires DESC;


SELECT 
    c.Country,
    d.year,
    COUNT(*) as hires_per_year
FROM fact_table f
JOIN dim_country c ON f.country_key = c.country_key
JOIN dim_date d ON f.date_key = d.date_key
WHERE f.hired = 1 
  AND c.Country IN ('USA', 'Brazil', 'Colombia', 'Ecuador')
GROUP BY c.Country, d.year
ORDER BY c.Country, d.year;


SELECT 
    ROUND(SUM(hired) * 100.0 / COUNT(*), 2) as hire_rate_percentage
FROM fact_table;


SELECT 
    t.Technology,
    ROUND(AVG(f."Code Challenge Score"), 2) as avg_code_score,
    ROUND(AVG(f."Technical Interview Score"), 2) as avg_technical_score,
    COUNT(*) as total_applications,
    SUM(f.hired) as total_hires,
    ROUND(SUM(f.hired) * 100.0 / COUNT(*), 2) as success_rate
FROM fact_table f
JOIN dim_technology t ON f.technology_key = t.technology_key
GROUP BY t.Technology
ORDER BY success_rate DESC;