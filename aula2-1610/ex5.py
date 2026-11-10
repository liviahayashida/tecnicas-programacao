class ContaJuridica:
    def __init__(self, razao_social, cnpj, inscricao_estadual, saldo):
        self.razao_social = razao_social
        self.cnpj = cnpj
        self.inscricao_estadual = inscricao_estadual
        self.saldo = saldo
        self.cartao_cnpj = False
        self.contrato_social = False

    def cadastrar_cartao_cnpj(self):
        self.cartao_cnpj = True

    def cadastrar_contrato_social(self):
        self.contrato_social = True


empresa = ContaJuridica("Minha Empresa LTDA", "12345678000199", "987654321", 50000.0)
empresa.cadastrar_cartao_cnpj()

print(empresa.cnpj)
print(empresa.saldo)
print(empresa.cartao_cnpj)
print(empresa.contrato_social)