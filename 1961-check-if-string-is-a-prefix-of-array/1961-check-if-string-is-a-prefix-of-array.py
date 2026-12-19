class Solution:
    def isPrefixString(self, s: str, words: List[str]) -> bool:
        t = ""

        for word in words:
            t += word
            if t == s:
                return True
            if len(t) >= len(s):
                return False

        return False