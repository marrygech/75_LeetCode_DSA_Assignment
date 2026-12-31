class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        n = len(grid)
        row_counts = Counter(tuple(row) for row in grid)
        pairs = 0
        for col_i in range(n):
            col = tuple(grid[row_i][col_i] for row_i in range(n))
            pairs += row_counts[col]
        return pairs       
