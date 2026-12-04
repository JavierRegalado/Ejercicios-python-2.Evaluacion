import csv

with (
    open("clientes.csv", mode="r", encoding="utf-8", newline="") as entrada,
    open(
        "clientes_limpios.csv", mode="w", encoding="utf-8", newline=""
    ) as salida,
):
  lector = csv.DictReader(entrada)
  escritor = csv.DictWriter(salida, fieldnames=lector.fieldnames)

  escritor.writeheader()

  for fila in lector:
    # 1. Quitar espacios sobrantes
    id_cliente = fila["id"].strip()
    nombre = fila["nombre"].strip()
    email = fila["email"].strip()

    # 2. Filtrar filas donde nombre o email estén vacíos
    if nombre and email:
      # 3. Capitalizar el nombre y escribir la fila limpia
      escritor.writerow(
          {"id": id_cliente, "nombre": nombre.capitalize(), "email": email}
      )