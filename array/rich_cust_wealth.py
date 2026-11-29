class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        res = []
        for i in accounts:
            res.append(sum(i))

        return max(res)
