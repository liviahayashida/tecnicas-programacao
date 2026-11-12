class Funcionario:
    def __init__(self, nome, cargo, salario):
        self.nome=nome
        self.cargo=cargo
        self.salario=salario

    def promover(self, novo_cargo, novo_salario):
        self.novo_cargo=novo_cargo
        self.novo_salario=novo_salario
        return f"Funcionario(a): {self.nome}\nNovo cargo: {self.novo_cargo}\nNovo salário: {self.novo_salario}"

meu_funcionario = Funcionario("Waldinelly", "Professora", 10000.00)
print("Nome:", meu_funcionario.nome)
print("Cargo:", meu_funcionario.cargo)
print("Salário: R$", meu_funcionario.salario)
print(meu_funcionario.promover("Coordenadora", 15000.00))