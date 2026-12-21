class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        n = len(arr)
        odd_sum = [0] * n
        even_sum = [0] * n
        total = odd_sum[0] = arr[0]

        for i in range(1, n):
            odd_sum[i] = even_sum[i-1] + arr[i] * (i // 2 + 1)
            even_sum[i] = odd_sum[i - 1] + arr[i] * ((i + 1) // 2)
            total += odd_sum[i]
        return total
