from filme import Filme
from cliente import Cliente

class Locadora:
    def __init__(self):
        self.catalogo = []
        self.clientes = []

    def cadastrar_filme(self, titulo, genero, ano, quantidade):
        filme = Filme(titulo, genero, ano, quantidade)
        self.catalogo.append(filme)
        print(f"✅ Filme '{titulo}' cadastrado.")

    def cadastrar_cliente(self, nome, email, id_cliente):
        cliente = Cliente(nome, email, id_cliente)
        self.clientes.append(cliente)
        print(f"✅ Cliente '{nome}' cadastrado.")

    def alugar_filme(self, id_cliente, titulo_filme):
        cliente = self._buscar_cliente(id_cliente)
        filme = self._buscar_filme(titulo_filme)

        if cliente and filme:
            if filme.quantidade > 0:
                cliente.filmes_alugados.append(filme)
                filme.quantidade -= 1
                print(f"🎉 '{filme.titulo}' alugado para {cliente.nome}.")
            else:
                print("⚠️ Filme indisponível.")
        else:
            print("❌ Cliente ou filme não encontrado.")

    def devolver_filme(self, id_cliente, titulo_filme):
        cliente = self._buscar_cliente(id_cliente)
        if cliente:
            for filme in cliente.filmes_alugados:
                if filme.titulo.lower() == titulo_filme.lower():
                    cliente.filmes_alugados.remove(filme)
                    filme.quantidade += 1
                    print(f"🔄 '{filme.titulo}' devolvido por {cliente.nome}.")
                    return
            print("⚠️ Filme não está na lista de alugados.")
        else:
            print("❌ Cliente não encontrado.")

    def listar_filmes(self):
        print("\n📽️ Filmes no Catálogo:")
        for filme in self.catalogo:
            print(filme)

    def listar_clientes(self):
        print("\n👥 Clientes Cadastrados:")
        for cliente in self.clientes:
            print(cliente)

    def _buscar_filme(self, titulo):
        return next((f for f in self.catalogo if f.titulo.lower() == titulo.lower()), None)

    def _buscar_cliente(self, id_cliente):
        return next((c for c in self.clientes if c.id_cliente == id_cliente), None)
