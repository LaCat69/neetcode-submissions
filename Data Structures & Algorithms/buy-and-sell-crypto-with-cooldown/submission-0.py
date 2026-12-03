class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}

        def dfs(i, can_buy):
            if i >= len(prices):
                return 0

            if (i, can_buy) in memo:
                return memo[(i, can_buy)]
    
            if can_buy:
                memo[(i, can_buy)] = max(dfs(i + 1, False) - prices[i], dfs(i + 1, True))

            if not can_buy:
                memo[(i, can_buy)] = max(dfs(i + 2, True) + prices[i], dfs(i + 1, False))

            return memo[(i, can_buy)]
            

        dfs(0, True)

        return memo[(0, True)]
