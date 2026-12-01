class Usuario:
    def cadastrar(self, nome, cpf, email):
        self.nome = nome
        self.cpf = cpf
        self.email = email


class Professor(Usuario):
    def emprestar_livro(self, nome_emprestimo):
        return f"O livro '{nome_emprestimo}' deve ser devolvido em 30 dias"


class Aluno(Usuario):
    def emprestar_livro(self, nome_emprestimo):
        return f"O livro '{nome_emprestimo}' deve ser devolvido em 7 dias"


class Bibliotecaria(Usuario):
    def consultar_livro(self, livro):
        return f"Livro encontrado: {livro.titulo}"


class Livro:
    def __init__(self, titulo, genero, autor, codigo_livro):
        self.titulo = titulo
        self.genero = genero
        self.autor = autor
        self.codigo_livro = codigo_livro
        self.__disponivel = True

    @property
    def disponivel(self):
        return self.__disponivel


# Execução do código
aluno_maria = Aluno()
aluno_maria.cadastrar("Maria", "12345678912", "maria@email.com")
print(aluno_maria.emprestar_livro("O Pequeno Príncipe"))

bibliotecaria_katia = Bibliotecaria()
bibliotecaria_katia.cadastrar("Katia", "11122233344", "katia@gmail.com")

pequeno_principe = Livro("O Pequeno Príncipe", "Fantasia", "Antoine", "1")
print(bibliotecaria_katia.consultar_livro(pequeno_principe))

print(
    f"Livro: {pequeno_principe.titulo} "
    f"| Autor: {pequeno_principe.autor} "
    f"| Disponível: {pequeno_principe.disponivel}"
)

aluno_maria = Aluno()
aluno_maria.cadastrar("Maria", "12345678912", "maria@email.com")
print(aluno_maria.emprestar_livro("O Pequeno Príncipe"))

bibliotecaria_katia = Bibliotecaria()
bibliotecaria_katia.cadastrar("Katia", "11122233344", "katia@gmail.com")

pequeno_principe = Livro("O Pequeno Príncipe", "Fantasia", "Antoine", "1")
print(bibliotecaria_katia.consultar_livro(pequeno_principe))