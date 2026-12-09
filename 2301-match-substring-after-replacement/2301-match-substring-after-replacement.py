class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mp = defaultdict(set)

        for a, b in mappings:
            mp[a].add(b)

        for i in range(len(s) - len(sub) + 1):
            for j in range(len(sub)):
                if s[i+j] != sub[j] and s[i+j] not in mp[sub[j]]:
                    break
            else:
                return True

        return False