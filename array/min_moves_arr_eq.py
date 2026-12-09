class Solution:
    def minMoves(self, nums: List[int]) -> int:
        max_n = max(nums)
        res = 0
        for n in nums:
            res += (max_n - n)

        return res
