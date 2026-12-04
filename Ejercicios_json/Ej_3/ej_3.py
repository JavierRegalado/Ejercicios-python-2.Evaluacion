import json

with open("usuarios.json", "r") as archivo:
    usuarios = json.load(archivo)

usuarios_filtrados = [usuario for usuario in usuarios if usuario["edad"] >= 20]

with open("usuarios_filtrados.json", "w") as archivo_filtrado:
    json.dump(usuarios_filtrados, archivo_filtrado, indent=4)