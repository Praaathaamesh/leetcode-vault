class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        zip_dict = list(zip(heights, names))
        zip_dict.sort(reverse = True)
        return [name for _ , name in zip_dict ]
