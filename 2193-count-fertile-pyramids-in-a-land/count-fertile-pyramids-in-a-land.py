class Solution:
    def countPyramids(self, grid: List[List[int]]) -> int:
        def count(g):
            m, n = len(g), len(g[0])
            total = 0
            # prev holds dp values for row i+1; start as all zeros (outside grid)
            prev = [0] * n
            for i in range(m - 1, -1, -1):
                cur = [0] * n
                for j in range(n):
                    if g[i][j] == 0:
                        continue
                    if i == m - 1 or j == 0 or j == n - 1:
                        cur[j] = 1
                    else:
                        cur[j] = min(prev[j - 1], prev[j], prev[j + 1]) + 1
                    total += cur[j] - 1  # pyramids of height 2..cur[j]
                prev = cur
            return total

        return count(grid) + count(grid[::-1])