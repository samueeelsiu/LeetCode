class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        rows, cols = len(land), len(land[0])
        ans = []

        for r in range(rows):
            for c in range(cols):
                if land[r][c] == 1:
                    end_r = r
                    while end_r + 1 < rows and land[end_r + 1][c] == 1:
                        end_r += 1

                    end_c = c
                    while end_c + 1 < cols and land[r][end_c + 1] == 1:
                        end_c += 1

                    for i in range(r, end_r + 1):
                        for j in range(c, end_c + 1):
                            land[i][j] = 0

                    ans.append([r, c, end_r, end_c])

        return ans