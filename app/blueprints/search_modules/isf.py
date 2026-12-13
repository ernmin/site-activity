import pandas as pd
import duckdb
from app.load_json import all_df

def search_isf(isf):
    ISF = all_df['ISF']
    site_activity = all_df['site_activity']
    system_baseline = all_df['system_baseline']
    query = """
    SELECT ISF, status AS Status, system_baseline AS SyBL, ISF.FK AS SiteID, date_of_site_activity AS Date, Title
    FROM ISF
    JOIN site_activity ON ISF.FK = site_activity.PK
    JOIN system_baseline ON ISF.FK = system_baseline.FK
    WHERE 1=1
    AND ISF = $isf
    """
    result_df = duckdb.query(query, params={"isf": isf}).to_df().to_dict(orient='records')
    print(result_df)
    return result_df