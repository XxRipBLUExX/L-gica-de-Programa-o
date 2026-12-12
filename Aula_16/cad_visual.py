import os
import json

os.system('cls' if os.name == 'nt' else 'clear')

alunos = []

print("Cadastro de Alunos")
print("------------------")
print("Digite 3 nomes dos alunos:")
print("\n")

for i in range(3):
 aluno = {}
 aluno["nome"] = input("Nome: ")
 alunos.append(aluno)

caminho = os.path.join(os.path.dirname(__file__), "txt", "alunos.json")
if os.path.exists(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        alunos_salvos = json.load(arquivo)
else:
    alunos_salvos = []

alunos_salvos.extend(alunos)

with open(caminho, "w", encoding="utf-8") as arquivo:
    json.dump(alunos_salvos, arquivo, ensure_ascii=False, indent=4)

from tkinter import messagebox
messagebox.showinfo(
 "Sistema",
 f"Alunos acrescentados com sucesso! Foram cadastrados {len(alunos)} novos alunos."
)
