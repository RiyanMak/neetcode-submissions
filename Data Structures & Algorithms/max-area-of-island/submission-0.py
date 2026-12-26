class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        maxArea = 0
        visited = set()
        directions = [[-1, 0], [1, 0], [0, 1], [0, -1]]

        def dfs(r, c) -> int:
            stack = [(r, c)]
            visited.add((r, c))
            area = 1

            while stack:
                ro, co = stack.pop()

                for dr, dc in directions:
                    checkRow = dr + ro
                    checkCol = dc + co

                    if (checkRow in range(rows) and
                        checkCol in range(cols) and
                        grid[checkRow][checkCol] == 1 and
                        (checkRow, checkCol) not in visited):
                            stack.append((checkRow, checkCol))
                            visited.add((checkRow, checkCol))
                            area += 1

            return area

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in visited:
                    maxArea = max(maxArea, dfs(r, c))

        return maxArea