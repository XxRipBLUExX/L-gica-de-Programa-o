import tkinter as tk
from tkinter import messagebox


def cadastrar():
    nome = entrada_nome.get()

    if nome.strip() == "":
        messagebox.showerror("Erro", "Digite um nome.")
        return

    messagebox.showinfo(
        "Cadastro",
        f"{nome} cadastrado com sucesso!"
    )


janela = tk.Tk()
janela.title("Cadastro")

entrada_nome = tk.Entry(janela)
entrada_nome.pack(padx=20, pady=10)

botao = tk.Button(
    janela,
    text="Cadastrar",
    command=cadastrar
)
botao.pack(pady=10)

janela.mainloop()