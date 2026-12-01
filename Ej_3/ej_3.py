import csv

with open('estudiantes.csv') as entrada:
    lector = list(csv.DictReader(entrada))
    for estudiante in lector:
        nombre = estudiante["nombre"]
        nota = int(estudiante["nota"])
        if nota >= 50:
            print(f"{nombre}-{nota}")
    