from typing import List

class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        first_index = {}
        for i, num in enumerate(sorted(nums)):
            if num not in first_index:
                first_index[num] = i
        return [first_index[num] for num in nums]
