class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        def traverse(amount, memo):
            if amount < 0:
                return -1
            if amount == 0:
                return 1

            if amount in memo:
                return memo[amount]

            minimum = float("inf")
            for coin in coins:
                num = traverse(amount - coin, memo)

                if num != -1:
                    minimum = min(minimum, num)

            if minimum == float("inf"):
                memo[amount] = -1
                return -1
            memo[amount] = minimum + 1
            return minimum + 1

        result = traverse(amount, {})
        return -1 if result == -1 else result - 1