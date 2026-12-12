import os
os.system("cls" if os.name == "nt" else "clear")

import csv

produtos = [
    {
        "codigo": codigo,
        "nome": f"Produto {codigo}",
        "preço": round(5.0 + (codigo * 3.75) % 995.0, 2),
        "quantidade": (codigo * 7) % 101,
    }
    for codigo in range(1, 1426)
]

caminho = os.path.join(os.path.dirname(__file__), "txt")
os.makedirs(caminho, exist_ok=True)
caminho_arquivo = os.path.join(caminho, "produtos.csv")

with open(caminho_arquivo, "w", newline="", encoding="utf-8") as arquivo:
    campos = ["codigo", "nome", "preço", "quantidade"]
    escritor = csv.DictWriter(arquivo, fieldnames=campos)
    escritor.writeheader()
    escritor.writerows(produtos)

print(f"{len(produtos)} produtos foram gravados em {caminho_arquivo}")