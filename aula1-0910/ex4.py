class Alunos:
    def __init__(self, nome, data_nascimento, telefone, email, cpf):
        self.nome=nome
        self.data_nascimento=data_nascimento
        self.telefone=telefone
        self.email=email
        self.cpf=cpf
        self.matriculado=False

    def matricular(self):
        self.matriculado=True
        print(f"{self.nome} esta matriculado(a).")

maria=Alunos("Maria", "10/10/2010", "19 99999-9999", "maria@gmail.com", "12345678901234")
maria.matricular()