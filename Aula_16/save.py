import os
os.system("cls" if os.name == "nt" else "clear")

arquivo = open("Aula_16/mensagem.txt", "w", encoding="utf-8")
arquivo.write("Olá, turma!\n")
arquivo.write("Estamos salvando dados.\n")
arquivo.close()