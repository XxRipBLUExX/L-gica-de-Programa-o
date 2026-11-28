import os
os.system("cls" if os.name == "nt" else "clear")


def somar(a, b):
    return a + b


def subtrair(a, b):
    return a - b


def multiplicar(a, b):
    return a * b


def dividir(a, b):
    return a / b


def mostrar_menu():
    print("\n")
    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Multiplicar")
    print("4 - Dividir")
    print("0 - Sair")
    print("\n")


def main():
    while True:
        mostrar_menu()

        try:
            opcao = int(input("Opção: "))
        except ValueError:
            print("\nDigite um número válido.\n")
            continue

        if opcao == 0:
            break

        if opcao not in (1, 2, 3, 4):
            print("Opção inválida")
            continue

        try:
            a = float(input("A: "))
            b = float(input("B: "))
        except ValueError:
            print("\nDigite os números usando números válidos.\n")
            continue

        if opcao == 1:
            print(somar(a, b))
        elif opcao == 2:
            print(subtrair(a, b))
        elif opcao == 3:
            print(multiplicar(a, b))
        elif opcao == 4:
            try:
                print(dividir(a, b))
            except ZeroDivisionError:
                print("\nNão é possível dividir por zero.\n")


if __name__ == "__main__":
    main()