import math


def ler_float(mensagem):
    while True:
        try:
            valor = float(input(mensagem).strip().replace(",", "."))
            if not math.isfinite(valor):
                raise ValueError
            return valor
        except ValueError:
            print("Digite um número válido.")


def ler_inteiro(mensagem):
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro válido.")


def bhaskara(a, b, c):
    if a == 0:
        raise ValueError("O coeficiente a não pode ser zero.")

    delta = b ** 2 - 4 * a * c
    if delta < 0:
        return None

    raiz_delta = math.sqrt(delta)
    return (-b + raiz_delta) / (2 * a), (-b - raiz_delta) / (2 * a)


def juros_compostos(capital, taxa_percentual, tempo):
    return capital * (1 + taxa_percentual / 100) ** tempo


def trigonometria(graus):
    angulo = math.radians(graus)
    seno = math.sin(angulo)
    cosseno = math.cos(angulo)
    tangente = None if math.isclose(cosseno, 0, abs_tol=1e-12) else seno / cosseno
    return seno, cosseno, tangente


def mostrar_menu():
    print("\n=== Matemática para Vestibulares ===")
    print("1 - Porcentagem")
    print("2 - Equação do 2º grau (Bhaskara)")
    print("3 - Teorema de Pitágoras")
    print("4 - Áreas de figuras planas")
    print("5 - Juros compostos")
    print("6 - Seno, cosseno e tangente")
    print("7 - Análise combinatória")
    print("0 - Sair")


def main():
    while True:
        mostrar_menu()
        opcao = ler_inteiro("Escolha uma opção: ")

        if opcao == 0:
            print("Até mais!")
            break

        if opcao == 1:
            percentual = ler_float("Percentual (%): ")
            valor = ler_float("Valor base: ")
            print(f"{percentual:g}% de {valor:g} = {valor * percentual / 100:.4f}")

        elif opcao == 2:
            a = ler_float("Coeficiente a: ")
            b = ler_float("Coeficiente b: ")
            c = ler_float("Coeficiente c: ")
            try:
                raizes = bhaskara(a, b, c)
                if raizes is None:
                    print("A equação não possui raízes reais.")
                else:
                    print(f"x1 = {raizes[0]:.4f}")
                    print(f"x2 = {raizes[1]:.4f}")
            except ValueError as erro:
                print(erro)

        elif opcao == 3:
            print("1 - Calcular a hipotenusa")
            print("2 - Calcular um cateto")
            tipo = ler_inteiro("Escolha uma opção: ")
            if tipo == 1:
                cateto1 = ler_float("Primeiro cateto: ")
                cateto2 = ler_float("Segundo cateto: ")
                if cateto1 <= 0 or cateto2 <= 0:
                    print("Os catetos devem ser positivos.")
                else:
                    print(f"Hipotenusa = {math.hypot(cateto1, cateto2):.4f}")
            elif tipo == 2:
                hipotenusa = ler_float("Hipotenusa: ")
                cateto = ler_float("Cateto conhecido: ")
                if hipotenusa <= 0 or cateto <= 0 or cateto >= hipotenusa:
                    print("A hipotenusa deve ser maior que o cateto conhecido.")
                else:
                    resultado = math.sqrt(hipotenusa ** 2 - cateto ** 2)
                    print(f"Cateto desconhecido = {resultado:.4f}")
            else:
                print("Opção inválida.")

        elif opcao == 4:
            print("1 - Quadrado")
            print("2 - Retângulo")
            print("3 - Triângulo")
            print("4 - Círculo")
            figura = ler_inteiro("Escolha uma figura: ")
            if figura == 1:
                lado = ler_float("Lado: ")
                area = lado ** 2
            elif figura == 2:
                base = ler_float("Base: ")
                altura = ler_float("Altura: ")
                area = base * altura
            elif figura == 3:
                base = ler_float("Base: ")
                altura = ler_float("Altura: ")
                area = base * altura / 2
            elif figura == 4:
                raio = ler_float("Raio: ")
                area = math.pi * raio ** 2
            else:
                print("Opção inválida.")
                continue

            if (figura == 1 and lado <= 0) or (figura in (2, 3) and (base <= 0 or altura <= 0)) or (figura == 4 and raio <= 0):
                print("As medidas devem ser positivas.")
            else:
                print(f"Área = {area:.4f}")

        elif opcao == 5:
            capital = ler_float("Capital inicial: ")
            taxa = ler_float("Taxa de juros por período (%): ")
            tempo = ler_float("Quantidade de períodos: ")
            if capital < 0 or taxa < 0 or tempo < 0:
                print("Capital, taxa e período não podem ser negativos.")
            else:
                montante = juros_compostos(capital, taxa, tempo)
                print(f"Montante = R$ {montante:.2f}")
                print(f"Juros = R$ {montante - capital:.2f}")

        elif opcao == 6:
            graus = ler_float("Ângulo em graus: ")
            seno, cosseno, tangente = trigonometria(graus)
            print(f"Seno = {seno:.4f}")
            print(f"Cosseno = {cosseno:.4f}")
            if tangente is None:
                print("Tangente indefinida para esse ângulo.")
            else:
                print(f"Tangente = {tangente:.4f}")

        elif opcao == 7:
            print("1 - Permutação simples (n!)")
            print("2 - Combinação (n! / (p! (n-p)!))")
            tipo = ler_inteiro("Escolha uma opção: ")
            n = ler_inteiro("Digite n: ")
            if n < 0:
                print("n deve ser maior ou igual a zero.")
            elif tipo == 1:
                print(f"Permutação = {math.factorial(n)}")
            elif tipo == 2:
                p = ler_inteiro("Digite p: ")
                if p < 0 or p > n:
                    print("p deve estar entre 0 e n.")
                else:
                    print(f"Combinação = {math.comb(n, p)}")
            else:
                print("Opção inválida.")

        else:
            print("Opção inválida. Escolha um número do menu.")


if __name__ == "__main__":
    main()
