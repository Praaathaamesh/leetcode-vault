class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        res = list()
        step = 0
        for n in nums:
            step += n
            res.append(step)
        return res
        
