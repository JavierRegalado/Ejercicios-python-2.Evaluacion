import json

with open("productos.json", "r") as archivo:
    productos = json.load(archivo)

for producto in productos:
    producto["precio"] *= 1.10

with open("productos_actualizados.json", "w") as archivo_actualizado:
    json.dump(productos, archivo_actualizado, indent=4)