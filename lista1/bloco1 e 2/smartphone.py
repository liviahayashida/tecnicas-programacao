class Smartphone:
    def __init__(self, marca, modelo, capacidade_bateria):
        self.marca=marca
        self.modelo=modelo
        self.capacidade_bateria=capacidade_bateria

    def carregar(self, minutos):
        self.minutos=minutos
        return f"Seu celular esta carregando, \nespere mais {self.minutos} minutos para que ele fique completo"

meu_smartphone = Smartphone("Samsung", "A56", 5000)
meu_smartphone2 = Smartphone("Apple", "iPhone 16", 4000)

print("Marca:", meu_smartphone.marca)
print("Modelo:", meu_smartphone.modelo)
print("Capacidade da bateria:", meu_smartphone.capacidade_bateria)
print(meu_smartphone.carregar(30))
print("Marca:", meu_smartphone2.marca)
print("Modelo:", meu_smartphone2.modelo)
print("Capacidade da bateria:", meu_smartphone2.capacidade_bateria)
print(meu_smartphone2.carregar(60))