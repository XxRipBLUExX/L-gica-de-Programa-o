import os
os.system("cls" if os.name == "nt" else "clear")

produtos = [
    {"codigo": 10, "nome": "Mouse"},
    {"codigo": 20, "nome": "Teclado"},
    {"codigo": 30, "nome": "Monitor"}
]

indice = {}
for produto in produtos:
    indice[produto["codigo"]] = produto

print(indice[20])