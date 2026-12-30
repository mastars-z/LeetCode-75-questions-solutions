class Solution:
    def increasingTriplet(self, nums: list[int]) -> bool:
        output = False
        first = float('inf')
        second = float('inf')
        index = 0
        while index < len(nums):
            if nums[index] < first:
                first = nums[index]
            elif nums[index] < second and nums[index] > first:
                second = nums[index]
            elif nums[index] > second and nums[index] > first:
                return True
            index += 1
        return False