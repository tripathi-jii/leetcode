
from typing import List

class Solution:
    def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
        n = len(items)

        freq = [0] * (n + 1)

        min_price = float('inf')

        for factor, price in items:
            freq[factor] += 1
            min_price = min(min_price, price)

        # Count items whose factors are divisible by each factor
        divisible = [0] * (n + 1)

        for d in range(1, n + 1):
            for j in range(d, n + 1, d):
                divisible[d] += freq[j]

        # Collect useful double-value purchases
        deals = []

        for factor, price in items:
            gain = divisible[factor] - 1

            if gain > 0 and price < 2 * min_price:
                deals.append((price, gain))

        # Buy the cheapest double-value units first
        deals.sort()

        ans = 0

        for price, gain in deals:
            buy = min(gain, budget // price)

            ans += buy * 2
            budget -= buy * price

        # Spend remaining budget on cheapest ordinary items
        ans += budget // min_price

        return ans
