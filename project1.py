import requests as r
import json as j


site = "https://api.openweathermap.org/data/2.5/weather"
api_key = "30c0aafe96ee4164a9f52826a68ac6fc"


city = input("Введите название города: ")


q = r.get(url=site, params={"q": "Moscow", "appid": api_key})
data = q.json()
print(data)
