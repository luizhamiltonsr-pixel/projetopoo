from models.plano import Plano

class PlanoMensal(Plano):
    def __init__(self):
        super().__init__("Mensal", 99.90, 1)
