class Eletrodomestico:
    def __init__(self,voltagem, preco):
        self.voltagem=voltagem
        self.preco=preco


class Microondas(Eletrodomestico):
    def __init__ (self, voltagem, preco, potencia_watts):
        super().__init__(voltagem, preco)
        self.potencia_watts=potencia_watts

    def funcionamento(self):
        return f"voltagem:{self.voltagem}\npreço: {self.preco}\npotência: {self.potencia_watts} watts"

meu_microondas= Microondas(220, 500, 1000)