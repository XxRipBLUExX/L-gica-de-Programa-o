import tkinter as tk
from tkinter import messagebox


def calcular_media(nota1, nota2):
    return (nota1 + nota2) / 2


def ao_calcular():
    try:
        nota1 = float(entrada_nota1.get())
        nota2 = float(entrada_nota2.get())

        if not 0 <= nota1 <= 10 or not 0 <= nota2 <= 10:
            messagebox.showerror("Erro", "Notas devem ficar entre 0 e 10.")
            return

        media = calcular_media(nota1, nota2)
        resultado.config(text=f"Média: {media:.2f}")

    except ValueError:
        messagebox.showerror("Erro", "Digite notas numéricas.")


janela = tk.Tk()
janela.title("Calculadora de Média")

entrada_nota1 = tk.Entry(janela)
entrada_nota1.pack(padx=20, pady=5)

entrada_nota2 = tk.Entry(janela)
entrada_nota2.pack(padx=20, pady=5)

botao = tk.Button(janela, text="Calcular", command=ao_calcular)
botao.pack(pady=10)

resultado = tk.Label(janela, text="Média: --")
resultado.pack(pady=10)

janela.mainloop()