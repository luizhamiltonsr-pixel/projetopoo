from models.plano import Plano


# Plano de 12 meses, com 20% de desconto
class PlanoAnual(Plano):
    def __init__(self):
        super().__init__("Anual", 99.90, 12)

    # reescreve o valor_total da classe Plano (polimorfismo)
    def valor_total(self):
        total = super().valor_total()
        return total * 0.80
