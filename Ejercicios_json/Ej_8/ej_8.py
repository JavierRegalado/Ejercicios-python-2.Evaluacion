import requests, json

url = "https://pokeapi.co/api/v2/pokemon/pikachu"

res= requests.get(url)

if res.status_code == 200:
    datos = res.json()

nombre = datos["name"]
altura = datos["height"]
tipo = datos["types"][0]["type"]["name"]

print(f"Nombre: {nombre}")
print(f"Altura: {altura}")
print(f"Tipo: {tipo}")
