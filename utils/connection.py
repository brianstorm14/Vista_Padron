import psycopg2
import json

def connect(path="db_config.json"):
    with open(path) as f:
        params = json.load(f)

    connection = psycopg2.connect(**params)
    return connection