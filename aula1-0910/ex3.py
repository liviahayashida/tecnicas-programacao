class  Filme:
    def __init__(self, nome, tipo, ano_lancamento):
        self.nome = nome
        self.tipo=tipo
        self.ano_lancamento=ano_lancamento
        self.favoritos=False

    def favoritar(self):
        self.favoritos=True
        print(f"Voce adicionou {self.nome} em seus filmes favoritos!! :)")



deVoltaParaOFuturo=Filme("De volta para o futuro", "Ficção  Científica", "1989")
esqueceramDeMim = Filme("Esqueceram de mim", "comédia infantil", "1990")
deVoltaParaOFuturo.favoritar()
esqueceramDeMim.favoritar()