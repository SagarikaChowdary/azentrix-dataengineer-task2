import requests
import pandas as pd
import os

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)
data = response.json()

df = pd.json_normalize(data)

os.makedirs("data/raw/api", exist_ok=True)
df.to_csv("data/raw/api/users_api.csv", index=False)

print("API data saved")