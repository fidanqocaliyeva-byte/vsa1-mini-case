class Product:

    def __init__(self, name, price, rating, idx=0):
        self.name = name
        self.price = price
        self.rating = rating
        self.idx = idx

    def __repr__(self):
        return f"Product({self.name}, {self.price}, {self.rating}, idx={self.idx})"