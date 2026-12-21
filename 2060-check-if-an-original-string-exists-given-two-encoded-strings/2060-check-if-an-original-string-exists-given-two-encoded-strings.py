class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        from functools import lru_cache

        @lru_cache(None)
        def dfs(i, j, diff):
            if i == len(s1) and j == len(s2):
                return diff == 0

            if i < len(s1) and s1[i].isdigit():
                num = 0
                for p in range(i, min(i + 3, len(s1))):
                    if not s1[p].isdigit():
                        break
                    num = num * 10 + int(s1[p])
                    if dfs(p + 1, j, diff + num):
                        return True

            if j < len(s2) and s2[j].isdigit():
                num = 0
                for p in range(j, min(j + 3, len(s2))):
                    if not s2[p].isdigit():
                        break
                    num = num * 10 + int(s2[p])
                    if dfs(i, p + 1, diff - num):
                        return True

            if diff > 0 and j < len(s2) and s2[j].isalpha():
                return dfs(i, j + 1, diff - 1)

            if diff < 0 and i < len(s1) and s1[i].isalpha():
                return dfs(i + 1, j, diff + 1)

            if diff == 0 and i < len(s1) and j < len(s2):
                if s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)