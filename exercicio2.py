class  Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    def aplicar_desconto(self, porcentagem):
        desconto = self.preco * porcentagem / 100
        self.preco -= desconto

# Criando um produto    
produto1 = Produto("Camiseta", 50.0)
print(f"Produto: {produto1.nome}")
print(f"Preço original: R${produto1.preco:.2f}")

# Aplicando um desconto de 8%
produto1.aplicar_desconto(5)
print(f"Preço com desconto: R${produto1.preco:.2f}")