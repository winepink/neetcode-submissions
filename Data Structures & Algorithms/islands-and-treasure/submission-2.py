class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        inf_val=2147483647
        rows=len(grid)
        cols=len(grid[0])
        queue=deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==0:
                    queue.append((r, c, 0))
        minutes = 0
        while queue:
            x, y, time = queue.popleft()
            minutes = max(minutes, time)
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny]==inf_val:
                    grid[nx][ny] = time + 1
                    queue.append((nx, ny, time + 1))