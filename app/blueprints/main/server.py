from flask import Flask, request, jsonify
# from flask_limiter import Limiter
# from flask_limiter.util import get_remote_address
# from flask_limiter.errors import RateLimitExceeded
from app.blueprints.main.user_table import transform_and_process_row
# from return_search import return_date
# from return_entries import return_entries, return_all_entries, refresh_data_cache
import pandas as pd
from app.blueprints.main import main_bp
from app.blueprints.search_modules.date import search_date
from app.blueprints.search_modules.site_activity import search_raw
from app.blueprints.search_modules.media import search_media
from app.blueprints.search_modules.test import search_test
from app.blueprints.search_modules.all_test import search_all_test
from app.blueprints.search_modules.isf import search_isf
from app.blueprints.search_modules.all_isf import search_all_isf
from app.blueprints.search_modules.sybl import search_sybl
from app.blueprints.search_modules.all_sybl import search_all_sybl


from app.load_json import all_df, init_db

# app = Flask(__name__)
# limiter = Limiter(
#     key_func=get_remote_address,
#     app=app,
#     default_limits=["20000 per day", "5000 per hour"],
#     storage_uri="memory://",
# )

@main_bp.route('/webhook', methods=['POST'])
def handle_sheets_update():
    response_headers = {"ngrok-skip-browser-warning": "true"}
    
    payload = request.json
    row_index = payload.get('approvedRowIndex')
    headers = payload.get('headers', [])
    row_data = payload.get('rowData', [])
    cell_value = payload.get('cellValue')
    
    if not row_data:
        return jsonify({"status": "no data received"}), 400, response_headers

    df = pd.DataFrame([row_data], columns=headers)
    
    print(f"\n--- [ALERT] Row {row_index} Has Been Received! ---")
    print(df)
    print("----------------------------------------------------\n")
    
    transform_and_process_row(row_data, headers, row_index, cell_value)
    # refresh_data_cache()
    init_db()

    return jsonify({"status": "success", "processed_row": row_index}), 200, response_headers

@main_bp.route('/searchdate', methods=['GET'])
# @limiter.limit("1 per second")
def get_entries():
    response_headers = {"ngrok-skip-browser-warning": "true"}
    search_from = request.args.get('searchFrom')
    search_to = request.args.get('searchTo')
    print(f"Heroku sent me this variable: {search_from, search_to}")
    print(all_df.keys())
    filtered_dates = search_date(search_from, search_to)
    print('filtered', filtered_dates)
    return filtered_dates

    # if received_var == 'ALLzxc':
    #     json_rows = return_all_entries()
    #     print(json_rows)
    #     return json_rows
    # else:
    #     json_filtered_rows = return_entries(received_var)
    #     print(type(json_filtered_rows))
    #     print(json_filtered_rows)
    #     return json_filtered_rows

@main_bp.route('/searchkey', methods=['GET'])
# @limiter.limit("1 per second")
def get_entries_key():
    response_headers = {"ngrok-skip-browser-warning": "true"}
    primary_key = request.args.get('siteID')
    print(f"Heroku sent me this variable: {primary_key}")
    if primary_key == "":
        return [{'result': 'Enter a valid SiteID'}]
    print(all_df.keys())
    # site_activity = search_site_activity(primary_key)
    # site_activity = search_personnel(primary_key)
    site_activity = search_raw(primary_key)
    print(site_activity)
    return site_activity

@main_bp.route('/searchmedia', methods=['GET'])
# @limiter.limit("1 per second")
def get_media():
    response_headers = {"ngrok-skip-browser-warning": "true"}
    primary_key = request.args.get('siteID')
    print(f"Heroku sent me this variable: {primary_key}")
    if primary_key == "":
        return [{'result': 'Enter a valid SiteID for media'}]
    print(all_df.keys())
    # site_activity = search_site_activity(primary_key)
    # site_activity = search_personnel(primary_key)
    site_activity = search_media(primary_key)
    print(site_activity)
    return site_activity


@main_bp.route('/searchtest', methods=['GET'])
# @limiter.limit("1 per second")
def get_test():
    response_headers = {"ngrok-skip-browser-warning": "true"}
    testID = request.args.get('testID')
    print(f"Heroku sent me this variable: {testID}")
    if testID == "":
        return [{'result': 'Enter a valid testID'}]
    print(all_df.keys())
    # site_activity = search_site_activity(primary_key)
    # site_activity = search_personnel(primary_key)
    site_activity = search_test(testID)
    print(site_activity)
    return site_activity

@main_bp.route('/searchalltest', methods=['GET'])
# @limiter.limit("1 per second")
def get_alltest():
    response_headers = {"ngrok-skip-browser-warning": "true"}
    # testID = request.args.get('testID')
    # print(f"Heroku sent me this variable: {testID}")
    # if testID == "":
    #     return [{'result': 'Enter a valid testID'}]
    # print(all_df.keys())
    # site_activity = search_site_activity(primary_key)
    # site_activity = search_personnel(primary_key)
    site_activity = search_all_test()
    print(site_activity)
    return site_activity


@main_bp.route('/searchisf', methods=['GET'])
# @limiter.limit("1 per second")
def get_isf():
    response_headers = {"ngrok-skip-browser-warning": "true"}
    isf = request.args.get('isf')
    print(f"Heroku sent me this variable: {isf}")
    if isf == "":
        return [{'result': 'Enter a valid ISF'}]
    print(all_df.keys())
    # site_activity = search_site_activity(primary_key)
    # site_activity = search_personnel(primary_key)
    site_activity = search_isf(isf)
    print(site_activity)
    return site_activity



@main_bp.route('/searchallisf', methods=['GET'])
# @limiter.limit("1 per second")
def get_allisf():
    response_headers = {"ngrok-skip-browser-warning": "true"}
    # testID = request.args.get('testID')
    # print(f"Heroku sent me this variable: {testID}")
    # if testID == "":
    #     return [{'result': 'Enter a valid testID'}]
    # print(all_df.keys())
    # site_activity = search_site_activity(primary_key)
    # site_activity = search_personnel(primary_key)
    site_activity = search_all_isf()
    print(site_activity)
    return site_activity


@main_bp.route('/searchsybl', methods=['GET'])
# @limiter.limit("1 per second")
def get_sybl():
    response_headers = {"ngrok-skip-browser-warning": "true"}
    sybl = request.args.get('sybl')
    print(f"Heroku sent me this variable: {sybl}")
    if sybl == "":
        return [{'result': 'Enter a valid System Baseline'}]
    print(all_df.keys())
    # site_activity = search_site_activity(primary_key)
    # site_activity = search_personnel(primary_key)
    site_activity = search_sybl(sybl)
    print(site_activity)
    return site_activity

@main_bp.route('/searchallsybl', methods=['GET'])
# @limiter.limit("1 per second")
def get_allsybl():
    response_headers = {"ngrok-skip-browser-warning": "true"}
    # testID = request.args.get('testID')
    # print(f"Heroku sent me this variable: {testID}")
    # if testID == "":
    #     return [{'result': 'Enter a valid testID'}]
    # print(all_df.keys())
    # site_activity = search_site_activity(primary_key)
    # site_activity = search_personnel(primary_key)
    site_activity = search_all_sybl()
    print(site_activity)
    return site_activity
