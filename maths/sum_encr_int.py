class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:
        def encrypt(x: int):
            max_num, order = 0, 0
            while x > 0:
                dig = x % 10
                if dig > max_num:
                    max_num = dig
                    order += 1
                else:
                    order += 1
                x //= 10

            return max_num * ((10 ** order) - 1)/9

        return floor(sum([encrypt(n) for n in nums]))
