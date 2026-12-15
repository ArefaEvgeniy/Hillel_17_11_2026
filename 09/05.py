import requests


response = requests.get("https://kasta.ua/?main=tekhnika")
print(response.status_code)
print(response.content.decode("utf-8"))
