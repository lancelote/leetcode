DIGITS = "0123456789abcdef"


class Solution:
    def toHex(self, num: int) -> str:
        if num == 0:
            return "0"

        result: list[str] = []

        for _ in range(8):
            i = num % 16
            digit = DIGITS[i]
            result.append(digit)
            num = num // 16

        return "".join(result[::-1]).lstrip("0")
