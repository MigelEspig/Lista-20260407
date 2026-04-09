class produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

class produtoDesconto(produto):
    def __init__(self, nome, preco, desconto):
        super().__init__(nome, preco)
        self.desconto = desconto

    def calcular_preco_com_desconto(self):
        self.precoDesconto = self.preco * (1 - self.desconto)
        print(f"O preço do produto {self.nome} com desconto é: R${self.precoDesconto:.2f}")

produtoQualquer = produtoDesconto("Notebook", 3000, 0.1)

produtoQualquer.calcular_preco_com_desconto()