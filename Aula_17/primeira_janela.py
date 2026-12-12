import os
import tkinter as tk

#entry faz caixa de texto, onde o usuário pode digitar algo

def cumprimentar():
    print("Você clicou no botão!")

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

janela = tk.Tk()
janela.title("Meu primeiro programa visual")
janela.geometry("400x200")

botao_mensagem = tk.Button(
    janela,
    text="Mostrar mensagem",
    command=cumprimentar
)
botao_mensagem.pack(pady=10)

botao_limpar = tk.Button(
    janela,
    text="Limpar tela",
    command=limpar_tela
)
botao_limpar.pack(pady=10)

rotulo = tk.Label(
    janela,
    text="Use os botões abaixo."
)
rotulo.pack(pady=20)

janela.mainloop()
