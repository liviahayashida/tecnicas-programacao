class Animal:
    def __init__(self,nome):
        self.nome=nome

    def fazer_som(self):
        return "Este animal emite um som genérico"

class Cachorro(Animal):
    def fazer_som(self):
        return f"{self.nome} faz Au Au!"
