from collections import Counter
class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = sorted(Counter(s).values(), reverse=True)
        return sum(freq[k:])
