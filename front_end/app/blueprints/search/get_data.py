from app.settings import BACKEND_API_KEY, BACKEND_URL
from flask import request, jsonify
import requests
import pandas as pd

def get_data(site_data, route):
    if not BACKEND_API_KEY:
        return jsonify({"error": "Backend API credentials are not configured"}), 503

    print(site_data)
    print(BACKEND_URL)
    try:
        response = requests.get(
            BACKEND_URL + route,
            params=site_data,
            headers={"X-API-Key": BACKEND_API_KEY},
            timeout=5,
        )
        if response.status_code == 200:
            print("Success!")
            data_response = response.json()
            print(data_response)
            df = pd.DataFrame(response.json())
            print(route)
            # html_table = df.to_html(index=False)
            if route == 'searchkey':
                html_table = df.T.to_html(header=False)
            else:
                html_table = df.to_html(index=False)
            return jsonify({
                    "status": "success",
                    # "serverPayload": local_file_data.get('result', 'No match found')
                    "result": html_table
                })
        if response.status_code == 401:
            return jsonify({"error": "Backend authentication failed"}), 502
        elif response.status_code == 429:
            return jsonify({
                                "status": "success",
                                # "serverPayload": local_file_data.get('result', 'No match found')
                                "result": "You have clicked too many times, try again in a minute"
                            })

    except requests.exceptions.RequestException as error:
        print(f"Error: {error}")
        # resolve error
    return