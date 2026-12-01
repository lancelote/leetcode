class Solution:
    def longestPalindrome(self, s: str) -> int:
        result = 0
        counts: dict[str, int] = {}

        for x in s:
            counts[x] = counts.get(x, 0) + 1

        for v in counts.values():
            if v % 2 == 0:
                result += v
            elif result % 2 == 0:
                result += v
            else:
                result += v - 1

        return result
