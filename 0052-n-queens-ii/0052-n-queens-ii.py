from typing import Set


class Solution:
    def totalNQueens(self, n: int) -> int:
        cols: Set[int] = set()
        diag: Set[int] = set()       # row - col
        anti_diag: Set[int] = set()  # row + col

        def backtrack(row: int) -> int:
            if row == n:
                return 1

            solutions = 0
            for col in range(n):
                d = row - col
                ad = row + col

                if col in cols or d in diag or ad in anti_diag:
                    continue

                cols.add(col)
                diag.add(d)
                anti_diag.add(ad)

                solutions += backtrack(row + 1)

                cols.remove(col)
                diag.remove(d)
                anti_diag.remove(ad)

            return solutions

        return backtrack(0)