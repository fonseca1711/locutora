class Cliente:
    def __init__(self, nome, email, id_cliente):
        self.nome = nome
        self.email = email
        self.id_cliente = id_cliente
        self.filmes_alugados = []

    def __str__(self):
        alugados = ', '.join([filme.titulo for filme in self.filmes_alugados]) or "Nenhum"
        return f"{self.nome} (ID: {self.id_cliente}) - {self.email} | Alugados: {alugados}"
