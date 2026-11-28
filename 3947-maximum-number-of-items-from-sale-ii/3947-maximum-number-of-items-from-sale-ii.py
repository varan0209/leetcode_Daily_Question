class Solution(object):
    def maximumSaleItems(self, items, budget):
        # Find minimum price and maximum factor
        min_price = min(price for factor, price in items)
        max_factor = max(factor for factor, price in items)

        # Count frequency of each factor
        freq = [0] * (max_factor + 1)

        for factor, price in items:
            freq[factor] += 1

        # Count how many item types each factor can unlock
        for f in range(1, max_factor + 1):
            for multiple in range(2 * f, max_factor + 1, f):
                freq[f] += freq[multiple]

        # Collect useful double-value purchases by price
        bonus_items = []

        for factor, price in items:
            gain = freq[factor] - 1

            # Skip if this bonus purchase is not better
            # than buying two cheapest normal items
            if gain > 0 and price < 2 * min_price:
                bonus_items.append((price, gain))

        # Buy the cheapest bonus items first
        bonus_items.sort()

        answer = 0

        for price, count in bonus_items:
            if budget < price:
                break

            take = min(count, budget // price)

            answer += take * 2
            budget -= take * price

        # Use remaining budget to buy cheapest normal items
        answer += budget // min_price

        return answer