# Classe base dos planos da academia.
# PlanoMensal e PlanoAnual herdam desta classe.

class Plano:
    def __init__(self, nome, valor_mensal, duracao_meses):
        # atributos privados (encapsulamento)
        self.__nome = nome
        self.__valor_mensal = valor_mensal
        self.__duracao_meses = duracao_meses

    def get_nome(self):
        return self.__nome

    def get_valor_mensal(self):
        return self.__valor_mensal

    def get_duracao_meses(self):
        return self.__duracao_meses

    # quanto o aluno paga no plano inteiro
    def valor_total(self):
        return self.__valor_mensal * self.__duracao_meses

    def __str__(self):
        return f"{self.__nome} - R$ {self.valor_total():.2f} ({self.__duracao_meses} mes(es))"
