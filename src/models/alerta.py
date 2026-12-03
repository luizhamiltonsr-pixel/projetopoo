# Aviso sobre um aluno com a matricula vencida ou perto de vencer

class Alerta:
    def __init__(self, aluno, mensagem):
        self.__aluno = aluno
        self.__mensagem = mensagem

    def get_aluno(self):
        return self.__aluno

    def get_mensagem(self):
        return self.__mensagem

    def __str__(self):
        return f"{self.__aluno.get_nome()} ({self.__aluno.get_email()}): {self.__mensagem}"
