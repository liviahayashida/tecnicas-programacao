class Livro:
    def __init__(self, titulo, autor, paginas):
        self.titulo=titulo
        self.autor=autor
        self.paginas=paginas

    def detalhes(self):
        return f"O livro {self.titulo}, escrito por {self.autor}, possui {self.paginas} paginas"

harryPotter = Livro("Harry Potter", "JK Rowling", 500)
print(harryPotter.detalhes())