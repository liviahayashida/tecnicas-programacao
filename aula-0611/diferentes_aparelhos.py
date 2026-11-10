class TV:
    def ligar(self):
        return "Ligando a TV e exibindo a imagem"

class ArCondionado:
    def ligar(self):
        return "Ligando o Ar Condionado a 22C"

def ativar_aparelho(aparelho: {ligar}):
    print(aparelho.ligar())

ativar_aparelho(TV())
ativar_aparelho(ArCondionado())