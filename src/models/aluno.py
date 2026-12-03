from datetime import date, timedelta


class Aluno:
    def __init__(self, nome, email, plano, data_matricula=None, presencas=None):
        self.__nome = nome
        self.__email = email
        self.__plano = plano  # objeto da classe Plano

        if data_matricula is None:
            data_matricula = date.today()
        self.__data_matricula = data_matricula

        if presencas is None:
            presencas = []
        self.__presencas = presencas  # lista com as datas em que o aluno foi

    def get_nome(self):
        return self.__nome

    def get_email(self):
        return self.__email

    def get_plano(self):
        return self.__plano

    def get_data_matricula(self):
        return self.__data_matricula

    def get_presencas(self):
        return self.__presencas

    # marca a presenca de hoje, devolve False se ja marcou
    def registrar_presenca(self):
        hoje = str(date.today())
        if hoje in self.__presencas:
            return False
        self.__presencas.append(hoje)
        return True

    def total_presencas(self):
        return len(self.__presencas)

    # matricula + duracao do plano (30 dias por mes)
    def data_vencimento(self):
        dias = 30 * self.__plano.get_duracao_meses()
        return self.__data_matricula + timedelta(days=dias)

    # se o resultado for negativo, a matricula ja venceu
    def dias_para_vencer(self):
        return (self.data_vencimento() - date.today()).days
