-- sql_queries.sql
-- Consultas analíticas para Power BI

-- 1. Hires by Technology
SELECT 
    t.Technology,
    COUNT(*) as total_hires
FROM fact_applications f
JOIN dim_technology t 
    ON f.TechnologyKey = t.TechnologyKey
WHERE f.IsHired = 1
GROUP BY t.Technology
ORDER BY total_hires DESC
LIMIT 10;

-- 2. Hires by Year
SELECT 
    d.Year,
    COUNT(*) AS Total_Hires
FROM fact_applications f
JOIN dim_date d ON f.DateKey = d.DateKey
WHERE f.IsHired = 1
GROUP BY d.Year
ORDER BY d.Year;

-- 3. Hires by Seniority
SELECT 
    s.Seniority,
    COUNT(*) AS Total_Hires
FROM fact_applications f
JOIN dim_seniority s ON f.SeniorityKey = s.SeniorityKey
WHERE f.IsHired = 1
GROUP BY s.Seniority
ORDER BY Total_Hires DESC;

-- 4. Hires by Country over Years (USA, Brazil, Colombia, Ecuador)
SELECT 
    d.Year,
    c.Country,
    COUNT(*) AS Total_Hires
FROM fact_applications f
JOIN dim_candidate c ON f.CandidateKey = c.CandidateKey
JOIN dim_date d ON f.DateKey = d.DateKey
WHERE f.IsHired = 1 
  AND c.Country IN ('USA', 'Brazil', 'Colombia', 'Ecuador')
GROUP BY d.Year, c.Country
ORDER BY d.Year, c.Country;

-- 5. KPI Adicional: Hire Rate (%)
SELECT 
    t.Technology,
    COUNT(*) AS Total_Applications,
    SUM(f.IsHired) AS Total_Hires,
    ROUND(SUM(f.IsHired) * 100.0 / COUNT(*), 2) AS Hire_Rate_Percentage
FROM fact_applications f
JOIN dim_technology t ON f.TechnologyKey = t.TechnologyKey
GROUP BY t.Technology
ORDER BY Hire_Rate_Percentage DESC;

-- 6. KPI Adicional: Average Scores by Seniority
SELECT 
    s.Seniority,
    ROUND(AVG(f.CodeChallengeScore), 2) AS Avg_Code_Score,
    ROUND(AVG(f.TechnicalInterviewScore), 2) AS Avg_Technical_Score,
    ROUND((AVG(f.CodeChallengeScore) + AVG(f.TechnicalInterviewScore)) / 2, 2) AS Avg_Total_Score
FROM fact_applications f
JOIN dim_seniority s ON f.SeniorityKey = s.SeniorityKey
GROUP BY s.Seniority
ORDER BY Avg_Total_Score DESC;

-- 7. KPI Adicional: Performance by Experience Range
SELECT 
    CASE 
        WHEN f.Yoe < 2 THEN '0-2 years'
        WHEN f.Yoe BETWEEN 2 AND 5 THEN '2-5 years'
        WHEN f.Yoe BETWEEN 5 AND 10 THEN '5-10 years'
        ELSE '10+ years'
    END AS Experience_Range,
    COUNT(*) AS Total_Applications,
    SUM(f.IsHired) AS Hires,
    ROUND(SUM(f.IsHired) * 100.0 / COUNT(*), 2) AS Success_Rate
FROM fact_applications f
GROUP BY Experience_Range
ORDER BY Experience_Range;