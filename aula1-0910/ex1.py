class Carro:
    def __init__(self, marca, modelo):
        self.marca = marca,
        self.modelo=modelo,
        self.ligado=False

    def ligar(self):
        self.ligado=True,
        print(f"O seu {self.modelo} está ligado!!!!")

meu_carro = Carro("Toyota", "Corola")
outro_carro = Carro("Honda", "Civic")
meu_carro.ligar()
outro_carro.ligar()