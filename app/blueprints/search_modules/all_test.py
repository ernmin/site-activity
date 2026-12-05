import pandas as pd
import duckdb
from app.load_json import all_df

def search_all_test():
    # site_activity = all_df['site_activity']
    test_table = all_df['test']
    query = """
    SELECT *
    FROM
    (SELECT test AS Test, status AS Status, COUNT(status) AS Attempts
    FROM test_table
    WHERE 1=1
    GROUP BY test, status)
    ORDER BY split_part(Test, '.', 1),
             TRY_CAST(split_part(Test, '.', 2) AS INTEGER),
             Status
    """
    result_df = duckdb.query(query).to_df().to_dict(orient='records')
    print(result_df)
    return result_df


# SELECT test AS Test,
#     SUM(CASE WHEN status = "Passed" THEN 1 ELSE 0 END) AS Passed,
#     SUM(CASE WHEN status = "Failed" THEN 1 ELSE 0 END) AS Failed,
#     SUM(CASE WHEN status = "Pending" THEN 1 ELSE 0 END) AS Pending,
#     FROM test_table
#     WHERE 1=1
#     GROUP BY Test