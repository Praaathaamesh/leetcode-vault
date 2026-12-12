class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        all_sum = sum(nums)
        each_sum = 0

        for n in nums:
            while n > 0:
                dig = n % 10
                each_sum += dig
                n //= 10

        return abs(all_sum - each_sum)
