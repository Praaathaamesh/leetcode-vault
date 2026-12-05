class Solution:
    def minimumSum(self, num: int) -> int:
        digits = sorted(str(num))  # ['a', 'b', 'c', 'd'] in ascending order
        return int(digits[0] + digits[2]) + int(digits[1] + digits[3])
