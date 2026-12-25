class Detector:
    def __init__(self):
        self.last_price = 0

    def get_signal(self, current_price):
        if self.last_price == 0:
            self.last_price = current_price
            return "ESPERANDO"

        change = ((current_price - self.last_price) / self.last_price) * 100
        self.last_price = current_price

        if change > 0.05:
            return "COMPRA"

        elif change < -0.05:
            return "VENTA"

        return "NEUTRO"
