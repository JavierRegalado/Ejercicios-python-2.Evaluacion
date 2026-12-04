import json

producto = {"nombre": "Laptop", "precio": 750, "categoria": "Tecnologia"}

producto_ordenado = json.dumps(producto, indent=4, sort_keys=True)
producto_indentado = json.dumps(producto, indent=4)
producto_en_linea = json.dumps(producto)

print(producto_ordenado)
print(producto_indentado)
print(producto_en_linea)