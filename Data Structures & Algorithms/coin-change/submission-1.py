class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        table = [float("inf")] * (amount)

        if amount == 0:
            return 0

        for coin in coins:
            if coin <= amount:
                table[coin - 1] = 1

        for i in range(amount):

            for coin in coins:
                if i + coin < amount and table[i+coin] > table[i] + 1:
                    table[i+coin] =  table[i] + 1

        
        if table[amount - 1] == float('inf'):
            return -1
        return table[amount - 1]
        
