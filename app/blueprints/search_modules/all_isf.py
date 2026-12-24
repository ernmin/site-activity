import pandas as pd
import duckdb
from app.load_json import all_df

def search_all_isf():
    ISF = all_df['ISF']
    site_activity = all_df['site_activity']
    system_baseline = all_df['system_baseline']
    query = """
    SELECT ISF, status AS Status, system_baseline AS SyBL, ISF.FK AS SiteID, date_of_site_activity AS Date
    FROM ISF
    JOIN site_activity ON ISF.FK = site_activity.PK
    JOIN system_baseline ON ISF.FK = system_baseline.FK
    WHERE 1=1
    ORDER BY LENGTH(ISF), ISF
    """
    result_df = duckdb.query(query).to_df().to_dict(orient='records')
    print(result_df)
    return result_df


# def search_overview_isf():
#     ISF = all_df['ISF']
#     site_activity = all_df['site_activity']
#     system_baseline = all_df['system_baseline']
#     query = """
#     SELECT
#     CAST(SUM(CASE WHEN status = 'Opened' THEN 1 ELSE 0 END) AS INTEGER) AS Opened,
#     CAST(SUM(CASE WHEN status = 'Closed' THEN 1 ELSE 0 END) AS INTEGER) AS Closed,
#     CAST(SUM(CASE WHEN status = 'Pending' THEN 1 ELSE 0 END) AS INTEGER) AS Pending
#     FROM ISF
#     JOIN site_activity ON ISF.FK = site_activity.PK
#     JOIN system_baseline ON ISF.FK = system_baseline.FK
#     WHERE 1=1
#     """
#     result_df = duckdb.query(query).to_df().to_dict(orient='records')
#     print(result_df)
#     return result_df