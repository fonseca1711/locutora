class Filme:
    def __init__(self, titulo, genero, ano, quantidade):
        self.titulo = titulo
        self.genero = genero
        self.ano = ano
        self.quantidade = quantidade

    def __str__(self):
        return f"{self.titulo} ({self.ano}) - {self.genero} | Disponível: {self.quantidade}"
