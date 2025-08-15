import tkinter as tk
from tkinter import messagebox
from locadora import Locadora

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("🎬 Locadora de Filmes")
        self.locadora = Locadora()

        self.menu_principal()

    def limpar_tela(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def menu_principal(self):
        self.limpar_tela()
        tk.Label(self.root, text="Locadora de Filmes", font=("Arial", 16)).pack(pady=10)

        tk.Button(self.root, text="Cadastrar Filme", width=30, command=self.tela_cadastrar_filme).pack(pady=5)
        tk.Button(self.root, text="Cadastrar Cliente", width=30, command=self.tela_cadastrar_cliente).pack(pady=5)
        tk.Button(self.root, text="Alugar Filme", width=30, command=self.tela_alugar_filme).pack(pady=5)
        tk.Button(self.root, text="Devolver Filme", width=30, command=self.tela_devolver_filme).pack(pady=5)
        tk.Button(self.root, text="Listar Filmes", width=30, command=self.listar_filmes).pack(pady=5)
        tk.Button(self.root, text="Listar Clientes", width=30, command=self.listar_clientes).pack(pady=5)
        tk.Button(self.root, text="Sair", width=30, command=self.root.quit).pack(pady=20)

    def tela_cadastrar_filme(self):
        self.limpar_tela()
        tk.Label(self.root, text="Cadastrar Filme", font=("Arial", 14)).pack(pady=10)

        campos = ["Título", "Gênero", "Ano", "Quantidade"]
        entradas = []
        for campo in campos:
            tk.Label(self.root, text=campo).pack()
            entrada = tk.Entry(self.root)
            entrada.pack()
            entradas.append(entrada)

        def cadastrar():
            try:
                titulo = entradas[0].get()
                genero = entradas[1].get()
                ano = entradas[2].get()
                quantidade = int(entradas[3].get())
                self.locadora.cadastrar_filme(titulo, genero, ano, quantidade)
                messagebox.showinfo("Sucesso", f"Filme '{titulo}' cadastrado.")
                self.menu_principal()
            except ValueError:
                messagebox.showerror("Erro", "Quantidade deve ser um número.")

        tk.Button(self.root, text="Cadastrar", command=cadastrar).pack(pady=10)
        tk.Button(self.root, text="Voltar", command=self.menu_principal).pack()

    def tela_cadastrar_cliente(self):
        self.limpar_tela()
        tk.Label(self.root, text="Cadastrar Cliente", font=("Arial", 14)).pack(pady=10)

        campos = ["Nome", "Email", "ID"]
        entradas = []
        for campo in campos:
            tk.Label(self.root, text=campo).pack()
            entrada = tk.Entry(self.root)
            entrada.pack()
            entradas.append(entrada)

        def cadastrar():
            nome = entradas[0].get()
            email = entradas[1].get()
            id_cliente = entradas[2].get()
            self.locadora.cadastrar_cliente(nome, email, id_cliente)
            messagebox.showinfo("Sucesso", f"Cliente '{nome}' cadastrado.")
            self.menu_principal()

        tk.Button(self.root, text="Cadastrar", command=cadastrar).pack(pady=10)
        tk.Button(self.root, text="Voltar", command=self.menu_principal).pack()

    def tela_alugar_filme(self):
        self.limpar_tela()
        tk.Label(self.root, text="Alugar Filme", font=("Arial", 14)).pack(pady=10)

        tk.Label(self.root, text="ID do Cliente").pack()
        id_cliente = tk.Entry(self.root)
        id_cliente.pack()

        tk.Label(self.root, text="Título do Filme").pack()
        titulo = tk.Entry(self.root)
        titulo.pack()

        def alugar():
            self.locadora.alugar_filme(id_cliente.get(), titulo.get())
            self.menu_principal()

        tk.Button(self.root, text="Alugar", command=alugar).pack(pady=10)
        tk.Button(self.root, text="Voltar", command=self.menu_principal).pack()

    def tela_devolver_filme(self):
        self.limpar_tela()
        tk.Label(self.root, text="Devolver Filme", font=("Arial", 14)).pack(pady=10)

        tk.Label(self.root, text="ID do Cliente").pack()
        id_cliente = tk.Entry(self.root)
        id_cliente.pack()

        tk.Label(self.root, text="Título do Filme").pack()
        titulo = tk.Entry(self.root)
        titulo.pack()

        def devolver():
            self.locadora.devolver_filme(id_cliente.get(), titulo.get())
            self.menu_principal()

        tk.Button(self.root, text="Devolver", command=devolver).pack(pady=10)
        tk.Button(self.root, text="Voltar", command=self.menu_principal).pack()

    def listar_filmes(self):
        self.limpar_tela()
        tk.Label(self.root, text="Filmes Cadastrados", font=("Arial", 14)).pack(pady=10)
        for filme in self.locadora.catalogo:
            tk.Label(self.root, text=str(filme)).pack()
        tk.Button(self.root, text="Voltar", command=self.menu_principal).pack(pady=10)

    def listar_clientes(self):
        self.limpar_tela()
        tk.Label(self.root, text="Clientes Cadastrados", font=("Arial", 14)).pack(pady=10)
        for cliente in self.locadora.clientes:
            tk.Label(self.root, text=str(cliente)).pack()
        tk.Button(self.root, text="Voltar", command=self.menu_principal).pack(pady=10)


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()
