import os
os.system('cls' if os.name == 'nt' else 'clear')

try:
    idade = int(input("Digite sua idade: "))
    print(f"Idade: {idade}")
except ValueError:
    print("Digite a idade usando números inteiros.")
