class Solution:
    def maxOperations(self, nums: list[int], k: int) -> int:
        count = 0
        nums.sort()
        first, second = 0, len(nums) - 1
        while first < second:
            if nums[first] + nums[second] == k:
                count += 1
                first += 1
                second -= 1
            else:
                if nums[first] + nums[second] < k:
                    first += 1
                else: 
                    second -= 1
        return count