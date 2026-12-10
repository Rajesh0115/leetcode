class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        b = set(nums)
        count = 1
        a = []
        while count <= len(nums):
            if count not in b:
                a.append(count)
            count += 1
        return a