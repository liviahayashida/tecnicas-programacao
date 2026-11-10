class Cofrinho:
    def __init__(self):
        self.__dinheiro =0.0

    def depositar(self, valor :{__gt__}):
        if valor>0:
            self.__dinheiro+=valor
            print(f"Depositado com sucesso: R$ {valor:.2f}")
        else:
            print("Erro: Valor inválido")
    def ver_saldo(self):
        return self.__dinheiro

meu_cofre=Cofrinho()
meu_cofre.depositar(50.00)
meu_cofre.depositar(100.00)
print(f"Saldo atual no cofre: R${meu_cofre.ver_saldo()}")