import requests, json

url = "https://pokeapi.co/api/v2/pokemon/pikachu"

res= requests.get(url)

if res.status_code == 200:
    datos = res.json()

with open("pikachu.json", "w") as archivo:
    json.dump(datos, archivo, indent=4)
