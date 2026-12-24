# app/blueprints/dashboard/routes.py
from flask import render_template, request, jsonify
from app.blueprints.search import search_bp
from app.blueprints.search.get_data import get_data
from app.blueprints.search.get_media import get_media

@search_bp.route('/date')
def date():
    return render_template('search/date.html')

@search_bp.route('/key')
def key():
    return render_template('search/key.html')

@search_bp.route('/test')
def test():
    return render_template('search/test.html')

@search_bp.route('/isf')
def isf():
    return render_template('search/isf.html')

@search_bp.route('/sybl')
def sybl():
    return render_template('search/sybl.html')

@search_bp.route('/searchdate', methods=['POST'])
def searchdate():
    site_data = request.get_json()
    dateFrom = site_data.get('searchFrom', '')
    dateTo = site_data.get('searchTo', '')
    table = get_data(site_data, 'searchdate')
    return table
    # send data to server.py at this point
    # return jsonify(result=f"{dateFrom} {dateTo}")


@search_bp.route('/searchkey', methods=['POST'])
def searchkey():
    site_data = request.get_json()
    siteID = site_data.get('siteID', '')
    table = get_data(site_data, 'searchkey')
    return table


@search_bp.route('/searchmedia', methods=['POST'])
def searchmedia():
    site_data = request.get_json()
    siteID = site_data.get('siteID', '')
    table = get_media(site_data, 'searchmedia')
    # Maybe use get_data since the data returned is a table of links only
    return table
    # return {'test': 'testing'}

@search_bp.route('/searchtest', methods=['POST'])
def searchtest():
    site_data = request.get_json()
    siteID = site_data.get('testID', '')
    table = get_data(site_data, 'searchtest')
    # Maybe use get_data since the data returned is a table of links only
    return table
    # return {'test': 'testing'}

@search_bp.route('/searchalltest', methods=['POST'])
def searchalltest():
    site_data = request.get_json()
    # siteID = site_data.get('testID', '')
    table = get_data(site_data, 'searchalltest')
    # Maybe use get_data since the data returned is a table of links only
    return table

@search_bp.route('/searchisf', methods=['POST'])
def searchisf():
    site_data = request.get_json()
    # siteID = site_data.get('testID', '')
    table = get_data(site_data, 'searchisf')
    # Maybe use get_data since the data returned is a table of links only
    return table

@search_bp.route('/searchallisf', methods=['POST'])
def searchallisf():
    site_data = request.get_json()
    # siteID = site_data.get('testID', '')
    table = get_data(site_data, 'searchallisf')
    # Maybe use get_data since the data returned is a table of links only
    return table

# @search_bp.route('/searchoverviewisf', methods=['POST'])
# def searchoverviewisf():
#     site_data = request.get_json()
#     # siteID = site_data.get('testID', '')
#     table = get_data(site_data, 'searchoverviewisf')
#     # Maybe use get_data since the data returned is a table of links only
#     return table

@search_bp.route('/searchsybl', methods=['POST'])
def searchsybl():
    site_data = request.get_json()
    # siteID = site_data.get('testID', '')
    table = get_data(site_data, 'searchsybl')
    # Maybe use get_data since the data returned is a table of links only
    # return {'test': 'testing'}
    return table

@search_bp.route('/searchsyblisf', methods=['POST'])
def searchsyblisf():
    site_data = request.get_json()
    # siteID = site_data.get('testID', '')
    table = get_data(site_data, 'searchsyblisf')
    # Maybe use get_data since the data returned is a table of links only
    # return {'test': 'testing'}
    return table

@search_bp.route('/searchallsybl', methods=['POST'])
def searchallsybl():
    site_data = request.get_json()
    # siteID = site_data.get('testID', '')
    table = get_data(site_data, 'searchallsybl')
    # Maybe use get_data since the data returned is a table of links only
    # return {'test': 'testing'}
    return table