class Solution:
    def numberOfEmployeesWhoMetTarget(self, hours: List[int], target: int) -> int:
        res = 0
        for hrs in hours:
            if hrs >= target:
                res += 1
        return res
        
