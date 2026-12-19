import pandas as pd
import duckdb
from app.load_json import all_df

def search_all_sybl():
    site_activity = all_df['site_activity']
    system_baseline = all_df['system_baseline']
    test_table = all_df['test']
    query = """
    SELECT system_baseline AS SyBL, 
    CAST(SUM(CASE WHEN test_table.status = 'Passed' THEN 1 ELSE 0 END) AS INTEGER) AS Passed,
    CAST(SUM(CASE WHEN status = 'Failed' THEN 1 ELSE 0 END) AS INTEGER) AS Failed,
    CAST(SUM(CASE WHEN status = 'Pending' THEN 1 ELSE 0 END) AS INTEGER) AS Pending,
    COUNT(test_table.test) AS TestCount
    FROM system_baseline
    JOIN site_activity ON site_activity.PK = system_baseline.FK
    JOIN test_table ON test_table.FK = system_baseline.FK
    WHERE 1=1
    GROUP BY SyBL
    ORDER BY SyBL
    """
    result_df = duckdb.query(query).to_df().to_dict(orient='records')
    print(result_df)
    return result_df