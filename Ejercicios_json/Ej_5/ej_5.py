import json

datos = {
        "empresa": "TechWorld",
        "empleados": [
            {
                "id": 1,
                "nombre": "Ana",
                "direccion": {"ciudad": "Madrid", "codigo_postal": "28001"}
            },
            {
                "id": 2,
                "nombre": "Luis",
                "direccion": {"ciudad": "Sevilla", "codigo_postal": "41002"}
            }
        ]
    }



print(f"{datos['empleados'][0]['nombre']} vive en {datos['empleados'][0]['direccion']['ciudad']}.")
print(f"{datos['empleados'][1]['nombre']} vive en {datos['empleados'][1]['direccion']['ciudad']}.")