import tkinter as tk
def cumprimentar():
 print("Botão clicado!")
janela = tk.Tk()
botao = tk.Button(
 janela,
 text="Clique aqui",
 command=cumprimentar
)
botao.pack(padx=40, pady=40)
janela.mainloop()
