# Last updated: 11/30/2026, 10:33:45 PM
1class Solution:
2    def diagonalSum(self, mat: list[list[int]]) -> int:
3        n = len(mat)
4        total = 0
5        for i in range(n):
6            total += mat[i][i]
7            total += mat[i][n - 1 - i]
8        if n % 2 == 1:
9            total -= mat[n // 2][n // 2]
10        return total