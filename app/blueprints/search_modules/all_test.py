import pandas as pd
import duckdb
from app.load_json import all_df

def search_all_test():
    site_activity = all_df['site_activity']
    test_table = all_df['test']
    query = """
    SELECT test AS Test,
    CAST(SUM(CASE WHEN status = 'Passed' THEN 1 ELSE 0 END) AS INTEGER) AS Passed,
    CAST(SUM(CASE WHEN status = 'Failed' THEN 1 ELSE 0 END) AS INTEGER) AS Failed,
    CAST(SUM(CASE WHEN status = 'Pending' THEN 1 ELSE 0 END) AS INTEGER) AS Pending
    FROM test_table
    JOIN site_activity ON site_activity.PK = test_table.FK
    WHERE 1=1
    GROUP BY test, status
    ORDER BY split_part(Test, '.', 1),
             TRY_CAST(split_part(Test, '.', 2) AS INTEGER),
             Status
    """
    result_df = duckdb.query(query).to_df().to_dict(orient='records')
    print(result_df)
    return result_df