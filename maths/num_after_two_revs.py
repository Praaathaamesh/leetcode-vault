class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
        def revnum(n: int) -> int:
            rev = 0
            while n > 0:
                dig = n % 10
                rev = rev * 10 + dig
                n //= 10
            return rev

        n = num

        return n == revnum(revnum(n))
