import os
os.system("cls" if os.name == "nt" else "clear")

import csv
alunos = [
    {"nome": "Pedro", "idade": 17, "media": 10.0},
]
with open("Aula_16/txt/alunos.csv", "w", newline="", encoding="utf-8") as arquivo:
    campos = ["nome", "idade", "media"]
    escritor = csv.DictWriter(arquivo, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(alunos)