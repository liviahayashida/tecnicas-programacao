class Animais:
    def __init__(self, nome, especie, cor):
        self.nome=nome
        self.especie=especie
        self.cor=cor
        self.barrulho=False

    def fazer_barrulho(self):
        self.barrulho=True
        print(f"{self.nome}, o {self.especie}, esta fazendo barrulho")
        
mel=Animais("mel", "gato", "preto")
thor=Animais("thor", "cachorro", "caramelo")
thor.fazer_barrulho()
