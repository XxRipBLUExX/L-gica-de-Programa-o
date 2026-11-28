from utilidades import limpar_tela

limpar_tela()
import random
secreto = random.randint(1, 5)
palpite = int(input("Adivinhe um número de 1 a 5: "))
if palpite == secreto:
    print("Você acertou!")
else:
    print(f"O número era {secreto}.")