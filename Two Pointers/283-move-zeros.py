class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        if(len(nums) <= 1):
            return nums
        holder, seeker = 0, 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[holder], nums[seeker] = nums[seeker], nums[holder]
                holder += 1
            seeker += 1
