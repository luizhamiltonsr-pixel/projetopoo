from models.plano import Plano
# parte do planoo mensal final
class PlanoMensal(Plano):
    def __init__(self):
        super().__init__("Mensal", 99.90, 1)
