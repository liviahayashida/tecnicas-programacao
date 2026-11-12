class Animal:
    def __init__(self, nome, idade):
        self.nome=nome
        self.idade=idade

    def fazer_som(self):
        return "Este animal esta fazendo um som"

class Gato(Animal):
    def __init__(self, nome, idade, raca):
        super().__init__(nome, idade)
        self.raca=raca

    def fazer_som(self):
        return "Miauuu!!!"
