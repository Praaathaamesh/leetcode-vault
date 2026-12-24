class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        
        def digsum(n: int) -> int:
            res = 0
            while n > 0:
                dig = n % 10
                res += dig
                n //= 10
            return res
            
        for idx, n in enumerate(nums):
            digsum_n = digsum(n)
            if digsum_n == idx:
                return digsum_n
            
        return -1
        
