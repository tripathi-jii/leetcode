
class Cashier:

    def __init__(self, n: int, discount: int, products: List[int], prices: List[int]):
        self.n = n
        self.discount = discount
        self.count = 0

        self.price_map = {}
        for i in range(len(products)):
            self.price_map[products[i]] = prices[i]

    def getBill(self, product: List[int], amount: List[int]) -> float:
        self.count += 1

        total = 0

        for i in range(len(product)):
            total += self.price_map[product[i]] * amount[i]

        if self.count == self.n:
            total = total * (100 - self.discount) / 100
            self.count = 0

        return float(total)
