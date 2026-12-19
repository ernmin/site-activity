import pandas as pd
import duckdb
from app.load_json import all_df

def search_sybl(sybl):
    site_activity = all_df['site_activity']
    system_baseline = all_df['system_baseline']
    test_table = all_df['test']
    query = """
    SELECT system_baseline AS SyBL, test AS Test, status, site_activity.PK AS SiteID, site_activity.date_of_site_activity AS Date
    FROM system_baseline
    JOIN site_activity ON site_activity.PK = system_baseline.FK
    JOIN test_table ON test_table.FK = system_baseline.FK
    WHERE 1=1
    AND system_baseline = $sybl
    ORDER BY Test
    """
    result_df = duckdb.query(query, params={"sybl": sybl}).to_df().to_dict(orient='records')
    print(result_df)
    return result_df