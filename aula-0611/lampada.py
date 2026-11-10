class Lampada:
    def __init__(self, cor):
        self.cor=cor
        self.ligada = False

    def acender(self):
        self.ligada =True
        return f"A lampada {self.cor} acendeu!!!!"

minha_lampada = Lampada("amarela")
print(minha_lampada.cor)
print(minha_lampada.acender())