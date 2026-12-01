class Cantor:
    def __init__(self, nome, estilo, ano_inicio):
        self.nome = nome,
        self.estilo= estilo,
        self.ano_inicio=ano_inicio,
        self.cantando=False

    def cantar(self):
        self.cantando=True,
        print(f"{self.nome} esta cantando!!")

kattyPerry=Cantor("Katty Perry", "Pop", "2008")
jorgeMateus=Cantor("Jorge e Mateus", "Sertanejo", "2010")
kattyPerry.cantar()
jorgeMateus.cantar()
