class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])
        memo = {}

        def dfs(r, c, prev):
            if (r < 0 or r == ROWS or
                c < 0 or c == COLS or
                prev >= matrix[r][c]):
                return 0

            if (r, c) in memo:
                return memo[(r, c)]

            res = 1
            res = max(
                1 + dfs(r + 1, c, matrix[r][c]),
                1 + dfs(r - 1, c, matrix[r][c]),
                1 + dfs(r, c + 1, matrix[r][c]),
                1 + dfs(r, c - 1, matrix[r][c]))

            memo[(r,c)] = res
            return memo[(r, c)]

            

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, -1)

        return max(memo.values())