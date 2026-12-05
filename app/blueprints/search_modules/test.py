import pandas as pd
import duckdb
from app.load_json import all_df

def search_test(testID):
    site_activity = all_df['site_activity']
    test_table = all_df['test']
    query = """
    SELECT PK AS ID, Date_of_Site_Activity AS Date, Title, status AS Status
    FROM site_activity
    JOIN test_table ON site_activity.PK = test_table.FK
    WHERE 1=1
    AND test_table.test = $testID

    """
    result_df = duckdb.query(query, params={"testID": testID}).to_df().to_dict(orient='records')
    print(result_df)
    return result_df