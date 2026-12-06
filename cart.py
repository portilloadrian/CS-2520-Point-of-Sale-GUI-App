# Handles the adding and removing of items in cart

class Cart:
    def __init__(self):
        self.items = []
        self.sum=0
        self.tax=0

    def add_items(self, item):
        self.items.append(item)
        self.sum += item["price"]
        self.tax += item["price"] * item["tax_rate"]

    def remove_items(self, item):
        self.items.remove(item)
        self.sum -= item["price"]
        self.tax -= item["price"] * item["tax_rate"]

    def clear(self):
        self.items = []
        self.sum = 0
        self.tax = 0

    def get_total(self):
        return self.sum

    def get_tax(self):
        return self.tax

cart = Cart()
