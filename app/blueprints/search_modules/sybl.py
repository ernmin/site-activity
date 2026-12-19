import pandas as pd
import duckdb
from app.load_json import all_df

def search_sybl(sybl):
    site_activity = all_df['site_activity']
    system_baseline = all_df['system_baseline']
    query = """
    SELECT system_baseline AS SyBL, site_activity.PK AS SiteID, site_activity.date_of_site_activity AS Date, Title
    FROM system_baseline
    JOIN site_activity ON site_activity.PK = system_baseline.FK
    WHERE 1=1
    AND system_baseline = $sybl
    """
    result_df = duckdb.query(query, params={"sybl": sybl}).to_df().to_dict(orient='records')
    print(result_df)
    return result_df