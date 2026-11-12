class Produto:
    def __init__(self, nome, preco, quantidade_estoque):
        self.nome=nome
        self.preco=preco
        self.quantidade_estoque=quantidade_estoque

    def valor_total_estoque(self):
        return f"O valor total é: {self.preco*self.quantidade_estoque}"

produto1 = Produto("Celular", 2000, 10)
produto2 = Produto("SmartPhone", 5000, 5)
produto3 = Produto("Notebook", 3500, 8)
print(produto1.valor_total_estoque())
print(produto2.valor_total_estoque())
print(produto3.valor_total_estoque())