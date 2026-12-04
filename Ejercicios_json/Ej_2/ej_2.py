import json

json_str = '{"producto": "Teclado", "precio": 45, "stock": true}'

python_obj = json.loads(json_str)
print(f"El producto {python_obj['producto']} cuesta {python_obj['precio']} euros.")