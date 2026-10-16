import requests
import yaml

url = "https://raw.githubusercontent.com/..."
response = requests.get(url)
data = yaml.safe_load(response.text)

print(data)
