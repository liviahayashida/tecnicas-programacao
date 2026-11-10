class Funcionario:
    def __init__(self, nome, salario):
        self.nome=nome
        self.salario=salario

    def trabalhar(self):
        return f"O funcionario {self.nome} esta trabalhando"

class Gerente(Funcionario):
    def __init__(self, nome, salario, senha_sistema):
        super.__init__(nome, salario)
        self.senha_sistema=senha_sistema

    def gerenciar(self):
        return f"O gerente {self.nome} esta aprovando os relatórios do sistema"

meu_gerente = Gerente(nome:"Carlos Silva", salario: 8000.00, senha_sistema: "admin123")

print(meu_gerente.trabalhar())
print(meu_gerente.gerenciar())
print(f"Salario: R$ {meu_gerente.salario:.2f}")
print(f"Senha de acesso: {meu_gerente.senha_sistema}")