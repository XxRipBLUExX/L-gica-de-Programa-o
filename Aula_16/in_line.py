import os
os.system("cls" if os.name == "nt" else "clear")

with open("Aula_16/mensagem.txt", "r", encoding="utf-8") as arquivo:
    for linha in arquivo:
        print(linha.strip())