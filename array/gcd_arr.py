import math

class Solution:
    def findGCD(self, nums: list[int]) -> int:
        n_max = max(nums)
        n_min = min(nums)

        return math.gcd(n_max, n_min)
