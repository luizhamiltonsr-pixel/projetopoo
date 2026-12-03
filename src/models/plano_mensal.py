from models.plano import Plano


# Plano de 1 mes, sem desconto
class PlanoMensal(Plano):
    def __init__(self):
        super().__init__("Mensal", 99.90, 1)
