class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        nums_copy = sorted(nums)
        return nums.index(nums_copy[-1])