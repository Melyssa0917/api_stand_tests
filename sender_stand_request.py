import requests
import configuration

def post_new_user(body):
    url = configuration.URL_SERVICE + configuration.CREATE_USER_PATH
    response = requests.post(url, json=body)
    return response

def get_users_table():
    url = configuration.URL_SERVICE + configuration.USERS_TABLE_PATH
    response = requests.get(url)
    return response

