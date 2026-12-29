class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        pos_map = {char:i for i, char in enumerate(s)}
        return sum(abs(pos_map[char] - i) for i, char in enumerate(t))
