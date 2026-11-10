class Smartphone:
    def __init__(self, marca, modelo, capacidade_bateria):
        self.marca=marca
        self.modelo=modelo
        self.capacidade_bateria=capacidade_bateria

    def carregar(self, minutos):
        self.minutos=minutos
        return f"Seu celular esta carregando, \nespere mais {self.minutos} minutos para que ele fique completo"

meu_smartphone = Smartphone("Samsung", "A56", 100)
print(meu_smartphone.carregar(30))

