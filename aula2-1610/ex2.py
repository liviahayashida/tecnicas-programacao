#tuplas 
diasSemana=("domingo", "segunda", "terca", "quarta", "quinta", "sexta", "sabado")
mesAno =("jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez")


#dict
livros={
    1: "Harry Potter e a pedra filosofal",
    2: "Harry Potter e o prisioneiro de askaban",
    3: "Harry Potter e o cálice de fogo",
    4: "Harry Potter e a Ordem da fenix",
    5: "Harry Potter e o enigma do príncipe"
}
print(livros)


#cadastro com lista
usuarios = []
usuario = input("Digite seu nome: ")

usuarios.append(usuario)
print(usuarios)


class Livros:
    def __init__(self, titulo, editora, anoLancamento, autor)
    self.titulo= titulo
    self.editora=editora
    self.anoLancamento=anoLancamento
    self.autor=autor


harryPotter = Livros("Harry Potter", "camaleao", "2000", "JK Rolling")
