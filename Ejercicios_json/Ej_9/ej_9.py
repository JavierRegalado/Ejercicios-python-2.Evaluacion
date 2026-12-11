import requests, json

url = "https://pokeapi.co/api/v2/pokemon?limit=20"
res= requests.get(url)

if res.status_code == 200:
    datos = res.json()
    for i in range(20):
        print(f"{i+1}. {datos['results'][i]['name']}")
