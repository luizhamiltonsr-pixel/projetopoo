import csv
import os
from datetime import date

from models.aluno import Aluno
from models.alerta import Alerta
from models.plano_mensal import PlanoMensal
from models.plano_anual import PlanoAnual

# o arquivo com os dados fica na pasta "dados", na raiz do projeto
RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PASTA = os.path.join(RAIZ, "dados")
ARQUIVO = os.path.join(PASTA, "alunos.csv")


# Guarda a lista de alunos e faz o que o menu pede (cadastrar, remover, etc.)
class Gerenciador:
    def __init__(self):
        self.__planos = {"Mensal": PlanoMensal(), "Anual": PlanoAnual()}
        self.__alunos = []
        self.carregar()

    def get_planos(self):
        return self.__planos

    def get_alunos(self):
        return self.__alunos

    # le os alunos do arquivo csv (se ele ja existir)
    def carregar(self):
        if not os.path.exists(ARQUIVO):
            return

        with open(ARQUIVO, newline="", encoding="utf-8") as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                plano = self.__planos[linha["plano"]]
                data = date.fromisoformat(linha["data_matricula"])

                if linha["presencas"] != "":
                    presencas = linha["presencas"].split(";")
                else:
                    presencas = []

                aluno = Aluno(linha["nome"], linha["email"], plano, data, presencas)
                self.__alunos.append(aluno)

    # grava todos os alunos no arquivo csv
    def salvar(self):
        os.makedirs(PASTA, exist_ok=True)

        with open(ARQUIVO, "w", newline="", encoding="utf-8") as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow(["nome", "email", "plano", "data_matricula", "presencas"])
            for a in self.__alunos:
                escritor.writerow([
                    a.get_nome(),
                    a.get_email(),
                    a.get_plano().get_nome(),
                    a.get_data_matricula().isoformat(),
                    ";".join(a.get_presencas()),
                ])

    # procura o aluno pelo email, devolve None se nao achar
    def buscar_aluno(self, email):
        for aluno in self.__alunos:
            if aluno.get_email().lower() == email.lower():
                return aluno
        return None

    def cadastrar_aluno(self, nome, email, nome_plano):
        if self.buscar_aluno(email) is not None:
            return False  # ja existe esse email
        novo = Aluno(nome, email, self.__planos[nome_plano])
        self.__alunos.append(novo)
        self.salvar()
        return True

    def remover_aluno(self, email):
        aluno = self.buscar_aluno(email)
        if aluno is None:
            return False
        self.__alunos.remove(aluno)
        self.salvar()
        return True

    # devolve "ok", "repetida" ou "nao_encontrado"
    def registrar_presenca(self, email):
        aluno = self.buscar_aluno(email)
        if aluno is None:
            return "nao_encontrado"
        if aluno.registrar_presenca():
            self.salvar()
            return "ok"
        return "repetida"

    # cria um alerta para quem esta com a matricula vencida
    # ou vencendo nos proximos dias
    def gerar_alertas(self, dias_limite=7):
        alertas = []
        for aluno in self.__alunos:
            dias = aluno.dias_para_vencer()
            if dias < 0:
                alertas.append(Alerta(aluno, f"matricula vencida ha {-dias} dia(s)"))
            elif dias <= dias_limite:
                alertas.append(Alerta(aluno, f"matricula vence em {dias} dia(s)"))
        return alertas
