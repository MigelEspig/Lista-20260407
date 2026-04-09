class pessoa:
    def __init__(self,nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print(f"Olá, meu nome é {self.nome} e tenho {self.idade} anos.")

class aluno(pessoa):
    def __init__(self,nome, idade, nota):
        super().__init__(nome, idade)
        self.nota = nota

    def apresentar(self):
        print(f"Olá, meu nome é {self.nome} e tenho {self.idade} anos.\nMinha nota é {self.nota}.")

alunoQualquer = aluno("Paulo", 17, 4.5)
alunoQualquer.apresentar()
