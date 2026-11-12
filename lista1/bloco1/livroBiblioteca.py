class Livro:
    def __init__(self, titulo, autor, disponivel=True):
        self.titulo=titulo
        self.autor=autor
        self.disponivel=disponivel

    def emprestar(self):
        self.disponivel=False
        return f"O livro {self.titulo} esta indisponível no momento"


meu_livro= Livro("Harry Potter", "JK Rowling")
print(meu_livro.emprestar())
print(meu_livro.emprestar())