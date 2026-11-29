class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid[0])
        heap = []
        heapq.heappush(heap, (grid[0][0], (0, 0)))
        dist = {(0, 0): grid[0][0]}

        while heap:
            curr_cost, node = heapq.heappop(heap)
            if dist[node] < curr_cost:
                continue

            for nei_i, nei_j in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nei = (nei_i + node[0], nei_j + node[1])
                if (nei[0] < 0 or nei[0] == n or
                    nei[1] < 0 or nei[1] == n or
                    nei == node):
                    continue

                cost = max(curr_cost, grid[nei[0]][nei[1]])
                if dist.get(nei, float("inf")) > cost:
                    dist[nei] = cost
                    heapq.heappush(heap, (cost, nei))

        return dist[(n-1, n-1)] 