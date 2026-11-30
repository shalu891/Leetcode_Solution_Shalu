class Cashier(object):

    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.price_map = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product, amount):
        self.count += 1
        bill = 0.0
        for p, a in zip(product, amount):
            bill += self.price_map[p] * a
        if self.count % self.n == 0:
            bill *= (100 - self.discount) / 100.0
        return bill