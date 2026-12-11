class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n = len(s)
        j0, j1 = 0, -1

        for c in t:
            a, b = j0, j1

            if a < n and s[a] == c:
                a += 1

            if b >= 0 and b < n and s[b] == c:
                b += 1

            if j0 < n:
                b = max(b, j0 + 1)

            j0, j1 = a, b

        return j0 == n or j1 == n