class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        nl = list()
        sl = list()

        for n in nums:
            if n < pivot:
                nl.append(n)
            elif n == pivot:
                sl.insert(0, n)
            else:
                sl.append(n)

        return nl + sl
