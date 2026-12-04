import json

python_obj = {"nombre": "Ana", "edad": 25, "activo": True, "cursos": ["Python", "JavaScript"]}

json_str = json.dumps(python_obj, indent=4)
print(json_str)