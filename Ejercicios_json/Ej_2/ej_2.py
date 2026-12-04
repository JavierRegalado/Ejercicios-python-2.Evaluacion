import json

json_str = '{"producto": "Teclado", "precio": 45, "stock": true}'

python_obj = json.loads(json_str)
print(python_obj)