import os
os.system("cls" if os.name == "nt" else "clear")

import csv

caminho = os.path.join(os.path.dirname(__file__), "txt", "produtos.csv")

with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
    produtos = list(csv.DictReader(arquivo))

print(f"{'Código':<10} {'Nome':<20} {'Preço':>12} {'Quantidade':>12}")
print("-" * 58)

for produto in produtos:
    codigo = produto["codigo"]
    nome = produto["nome"]
    preco = float(produto["preço"])
    quantidade = produto["quantidade"]
    print(f"{codigo:<10} {nome:<20} R$ {preco:>8.2f} {quantidade:>12}")