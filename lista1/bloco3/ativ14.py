class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular=titular
        self.saldo=saldo

class ContaPoupanca(ContaBancaria):
    def __init__(self,titular, saldo, taxa_rendimento):
        super().__init__(titular, saldo)
        self.taxa_rendimento=taxa_rendimento

    def aplicar_rendimento(self):
        self.saldo=self.saldo+(self.saldo*self.taxa_rendimento/100)
        return f"Saldo atualizado: {self.saldo:.2f}"