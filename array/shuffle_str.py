class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        hash_map = dict(zip(indices, s))
        return ''.join((dict(sorted(hash_map.items())).values()))
