from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @cache
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n and j == m:
                return diff == 0

            # 1. If s1[i] is a digit, expand consecutive digits (max length 3)
            if i < n and s1[i].isdigit():
                val = 0
                for k in range(i, min(n, i + 3)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + val):
                        return True
                return False

            # 2. If s2[j] is a digit, expand consecutive digits (max length 3)
            if j < m and s2[j].isdigit():
                val = 0
                for k in range(j, min(m, j + 3)):
                    if not s2[k].isdigit():
                        break
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - val):
                        return True
                return False

            # 3. Both current positions are either letters or at the end
            if diff == 0:
                if i < n and j < m and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)
                return False
            elif diff > 0:
                # s1 is ahead; consume one letter from s2
                return j < m and dfs(i, j + 1, diff - 1)
            else:
                # s2 is ahead; consume one letter from s1
                return i < n and dfs(i + 1, j, diff + 1)

        return dfs(0, 0, 0)