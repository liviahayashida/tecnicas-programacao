class Pessoa:
    def __init__(self, nome, idade_inicial):
        self.nome=nome
        self.__idade = idade_inicial

    def obter_idade(self):
        return self.__idade

    def fazer_aniversario(self):
        if self.__idade<120:
            self.__idade+=1
            print(f"Parabens {self.nome}, fez aniversario. Nova idade: {self.__idade}")
            else:
                print("Erro: Idade inválida detectada")

    if __name__ == "__main__":
        aluno=Pessoa(nome: "Mariana", idade_inicial:20)
        print(f"Nome do aluno:{aluno.nome}")
        print(f"Idade atual (consultada com seguraça): {aluno.obter_idade()} anos")

        aluno.fazer_aniversario()
    print(f"Idade final apos o aniversario: {aluno.obter_idade() anos}")