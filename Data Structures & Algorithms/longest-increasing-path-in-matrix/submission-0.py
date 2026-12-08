class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        ROWS, COLS = len(matrix), len(matrix[0])
        memo = {}

        def dfs(r, c, prev, curr_len):
            if (r < 0 or r == ROWS or
                c < 0 or c == COLS or
                prev >= matrix[r][c]):
                return curr_len

            if (r, c) in memo and memo[(r, c)] > curr_len:
                return memo[(r, c)]

            memo[(r, c)] = max(
                1 + dfs(r + 1, c, matrix[r][c], curr_len),
                1 + dfs(r - 1, c, matrix[r][c], curr_len),
                1 + dfs(r, c + 1, matrix[r][c], curr_len),
                1 + dfs(r, c - 1, matrix[r][c], curr_len))

            return memo[(r, c)]

            

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, -1, 0)

        res = 0
        for r in range(ROWS):
            for c in range(COLS):
                if memo.get((r, c), 0) > res:
                    res = memo[(r, c)]
        return res