from models.plano import Plano

class PlanoAnual(Plano):
    def __init__(self):
        super().__init__("Anual", 99.90, 12)
        
    def valor_total(self):
        total = super().valor_total()
        return total * 0.80
