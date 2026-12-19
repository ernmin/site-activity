import pandas as pd
import duckdb
from app.load_json import all_df

def search_test(testID):
    site_activity = all_df['site_activity']
    test_table = all_df['test']
    system_baseline = all_df['system_baseline']
    query = """
    SELECT PK AS ID, Date_of_Site_Activity AS Date, Title, system_baseline AS SyBL, status AS Status
    FROM site_activity
    JOIN test_table ON site_activity.PK = test_table.FK
    JOIN system_baseline ON site_activity.PK = system_baseline.FK
    WHERE 1=1
    AND test_table.test = $testID

    """
    result_df = duckdb.query(query, params={"testID": testID}).to_df().to_dict(orient='records')
    print(result_df)
    return result_df