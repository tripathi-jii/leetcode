class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        if not s or not words:
            return []

        from collections import Counter

        word_len = len(words[0])
        total = len(words) * word_len
        n = len(s)
        word_count = Counter(words)
        ans = []

        for i in range(word_len):
            left = i
            seen = Counter()
            count = 0

            for j in range(i, n - word_len + 1, word_len):
                word = s[j:j + word_len]

                if word in word_count:
                    seen[word] += 1
                    count += 1

                    while seen[word] > word_count[word]:
                        left_word = s[left:left + word_len]
                        seen[left_word] -= 1
                        left += word_len
                        count -= 1

                    if count == len(words):
                        ans.append(left)
                        left_word = s[left:left + word_len]
                        seen[left_word] -= 1
                        left += word_len
                        count -= 1

                else:
                    seen.clear()
                    count = 0
                    left = j + word_len

        return ans