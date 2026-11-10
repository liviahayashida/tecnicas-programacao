class ContaFisica:
    def __init__(self, maior_idade, cpf, rg, saldo):
        self.maior_idade = maior_idade
        self.cpf = cpf
        self.rg = rg
        self.saldo=saldo
        self.comprovante_renda = False
        self.comprovante_residencia = False

    def cadastrar_comprovante_renda(self):
        self.comprovante_renda = True
    def cadastrar_comprovante_residencia(self):
        self.comprovante_residencia = True

maria = ContaFisica(True, "12345678912", "123456789", 10000.0)
maria.cadastrar_comprovante_renda()
print(maria.cpf)
print(maria.saldo)
print(maria.comprovante_renda)