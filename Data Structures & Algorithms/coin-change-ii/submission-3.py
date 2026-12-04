class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        memo = {}

        def dfs(i, curr):
            if (i == len(coins) or curr > amount):
                return 0

            if (i, curr) in memo:
                return memo[(i, curr)]

            if curr == amount:
                return 1

            memo[(i, curr)] = dfs(i, curr + coins[i]) + dfs(i + 1, curr)

            return memo[(i, curr)] 

        dfs(0, 0)

        return memo.get((0, 0), 1)