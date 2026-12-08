class Solution:
    def balancedStringSplit(self, s: str) -> int:
        ans = 0
        balance = 0

        for ch in s:
            balance += 1 if ch == "L" else -1
            if balance == 0:
                ans += 1

        return ans
