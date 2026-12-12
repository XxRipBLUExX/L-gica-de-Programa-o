import math
import os

os.system("cls" if os.name == "nt" else "clear")

notas = [4.9, 5.0, 6.9, 7.0, 10.0, "6,5", True, False, "dez", 11, -1, float("inf"), float("-inf"), float("nan")]


def converter_nota(valor):
    if isinstance(valor, bool):
        raise ValueError("valores booleanos (True/False) não são notas.")

    if isinstance(valor, str):
        valor = valor.strip().replace(",", ".")

    try:
        nota = float(valor)
    except (TypeError, ValueError, OverflowError) as erro:
        raise ValueError("informe um número válido.") from erro

    if not math.isfinite(nota):
        raise ValueError("a nota precisa ser um número finito.")
    if not 0 <= nota <= 10:
        raise ValueError("a nota deve estar entre 0 e 10.")

    return nota


def definir_situacao(media):
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperação"
    else:
        return "Reprovado"


def calcular_media(valores):
    if not valores:
        raise ZeroDivisionError("não há notas válidas para calcular a média.")
    return sum(valores) / len(valores)


notas_validas = []

for valor in notas:
    try:
        nota = converter_nota(valor)
    except ValueError as erro:
        print(f"Nota inválida ({valor!r}): {erro}")
        continue

    notas_validas.append(nota)
    print(f"{nota:g} - {definir_situacao(nota)}")

try:
    media = calcular_media(notas_validas)
except ZeroDivisionError as erro:
    print(f"Não foi possível calcular a média: {erro}")
else:
    print(f"Média: {media:.2f} - {definir_situacao(media)}")
