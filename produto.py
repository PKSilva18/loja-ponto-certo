class Produto:
    def __init__(self, nome, preco, quantidade, codigo, categoria):
        self.nome = nome
        self._preco = 0
        self._quantidade = 0
        self.codigo = codigo
        self.categoria = categoria
        self.preco = preco
        self._validar_quantidade(quantidade)
        self._quantidade = quantidade

    @property
    def preco(self):
        return self._preco

    @preco.setter
    def preco(self, novo_preco):
        if novo_preco < 0:
            raise ValueError("O preço não pode ser negativo")
        self._preco = novo_preco

    @property
    def quantidade(self):
        return self._quantidade

    def _validar_quantidade(self, quantidade):
        if type(quantidade) is not int:
            raise ValueError("Quantidade deve ser um número inteiro")
        if quantidade < 0:
            raise ValueError("Quantidade não pode ser negativa")

    def adicionar_estoque(self, quantidade):
        self._validar_quantidade(quantidade)
        if quantidade == 0:
            raise ValueError("Entrada deve ser maior que zero")
        self._quantidade += quantidade

    def retirar_estoque(self, quantidade):
        self._validar_quantidade(quantidade)
        if quantidade == 0:
            raise ValueError("Saída deve ser maior que zero")
        if quantidade > self._quantidade:
            raise ValueError("Estoque insuficiente")
        self._quantidade -= quantidade

    def valor_total(self):
        return self.preco * self.quantidade
