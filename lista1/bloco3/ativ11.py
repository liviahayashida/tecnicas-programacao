class Usuario:
    def __init__(self, nome, email):
        self.nome=nome
        self.email=email

class Administrador(Usuario):
    def __init__(self,nome, email, nivel_acesso):
        super().__init__(nome, email)
        self.nivel_acesso=nivel_acesso
        