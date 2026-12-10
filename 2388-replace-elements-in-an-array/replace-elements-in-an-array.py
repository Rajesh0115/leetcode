class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        h_map = {}
        for i in range(len(nums)):
            h_map[nums[i]] = i
        for i in range(len(operations)):
            old = operations[i][0]
            new = operations[i][1]
            idx = h_map[old]
            nums[idx] = new
            h_map[new] = idx
        return nums