class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        

        direction = [(1, 0), (0, 1), (-1, 0), (0, -1)]

        ROWS, COLS = len(grid), len(grid[0])

        minWater = [(grid[0][0], 0, 0)]

        visited = set()

        while minWater:
            w1, r, c = heapq.heappop(minWater)

            if (r, c) in visited or r < 0 or r >= ROWS or c < 0 or c >= COLS:
                    continue

            visited.add((r, c))

            if r == ROWS - 1 and c == COLS - 1:
                return w1
            
            for dr, dc in direction:
                row, col = r + dr, c + dc

                if (row, col) in visited or row < 0 or row >= ROWS or col < 0 or col >= COLS:
                    continue
                heapq.heappush(minWater, (max(w1, grid[row][col]), row, col))


