import tkinter as tk
janela = tk.Tk()
janela.title("Meu primeiro programa visual")
janela.geometry("400x200")
rotulo = tk.Label(
 janela,
 text="Olá, turma!"
)
rotulo.pack(pady=40)
janela.mainloop()
