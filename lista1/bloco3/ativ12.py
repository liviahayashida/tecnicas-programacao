class Veiculo:
    def __init__(self, marca, ano):
        self.marca=marca
        self.ano=ano

class Caminhao(Veiculo):
    def __init__(self, marca, ano, capacidade_carga_toneladas):
        super().__init__(marca, ano)
        self.capacidade_carga_toneladas= capacidade_carga_toneladas

def descrever(self):
    return f"Marca: {self.marca}\nAno: {self.ano}\nCapacidade de carga: {self.capacidade_carga_toneladas} toneladas"

meu_caminhao = Caminhao("Volvo", 2026, 15)
print(meu_caminhao.descrever())