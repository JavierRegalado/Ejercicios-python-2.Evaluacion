import json, csv

with open("alumnos.csv", newline='') as csvfile:
    reader = csv.DictReader(csvfile)
    alumnos = [fila for fila in reader]

with open("alumnos.json", "w") as jsonfile:
    json.dump(alumnos, jsonfile, indent=4)