class Usuario:
    def __init__(self, nome_completo, email, senha):
        self.nome_completo = nome_completo
        self.email=email
        self.senha=senha

class Gerente(Usuario):
    def __init__(self, cnpj, razao_social, nome_empresa, nome_completo, email, senha):
        super().__init__(nome_completo, email, senha)
        self.cnpj=cnpj
        self.razao_social=razao_social
        self.nome_empresa=nome_empresa

class Funcioario(Usuario):
    def __init__(self, cpf, nome_completo, email, senha):
        super().__init__(nome_completo, email, senha)
        self.cpf=cpf


maria=Funcioario("maria", "maria@gmail", "123", "12345678901234")
print(maria)