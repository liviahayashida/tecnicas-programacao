class Cargo:
    def calcular_bonus(self, salario):
        return "Calculando bonus salarial"

class Desenvolvedor(Cargo):
    def calcular_bonus(self, salario):
        return f"bonus dev:  {salario*0.5:.2f}"

class Gerente(Cargo):
    def calcular_bonus(self, salario):
        return f"bonus gerente: {salario*0.15:.2f}"

meu_cargo = Desenvolvedor()
meu_cargo2 = Gerente()
print(meu_cargo.calcular_bonus(5000))
print(meu_cargo2.calcular_bonus(8000))