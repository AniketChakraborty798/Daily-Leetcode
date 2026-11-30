from typing import List

class Cashier:
    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.price = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.count += 1
        bill = sum(self.price[p] * a for p, a in zip(product, amount))
        if self.count % self.n == 0:
            bill *= (100 - self.discount) / 100
        return float(bill)