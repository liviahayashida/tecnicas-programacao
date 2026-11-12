class Instrumento:
    def tocar(self):
        return "instrumento tocando"


class Violao(Instrumento):
    def tocar(self):
        return "violao tocando"


class Bateria(Instrumento):
    def tocar(self):
        return "bateria tocando"


meu_instrumento = Violao()
meu_instrumento2 = Bateria()
print(meu_instrumento.tocar())
print(meu_instrumento2.tocar())