class FreteSedex:
    def calcular_preco(self, peso):
        return f"rete Sedex: {peso*10:.2f}"

class FreteTransportadora:
    def calcular_preco(self, peso):
        return f" frete pela transportadora: {peso*7:.2f}"

def calcular_frete(frete, peso):
    return frete.calcular_preco(peso)


meu_frete = FreteSedex()
meu_frete2 = FreteTransportadora()
print(calcular_frete(meu_frete, 2))
print(calcular_frete(meu_frete2, 10))