import requests
import pandas as pd
import matplotlib.pyplot as plt

#Defining NASA API endpoint and parameters
import requests
url = 'https://api.nasa.gov/neo/rest/v1/feed?'
params = {
    'start_date': '2026-12-17',
    'end_date': '2026-12-23',
    'api_key': 'DEMO_KEY'
}

#Send request and check for success
response = requests.get(url, params=params)
print(response.status_code)

data = response.json()

#Show returned information
print(type(data))
print(data.keys())
print("Total asteroids:", data['element_count'])
print("Dates Available:", data['near_earth_objects'].keys())