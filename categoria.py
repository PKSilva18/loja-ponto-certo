class Categoria:
    def __init__(self, codigo, nome, descricao=""):
        self.codigo = codigo
        self.nome = nome
        self.descricao = descricao

    def exibir(self):
        return f"{self.codigo} - {self.nome}"
