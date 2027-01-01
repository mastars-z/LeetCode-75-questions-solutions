class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        start, end, skip, count, max_count = 0, 0, 0, 0, 0
        if 0 not in nums:
            return len(nums) - 1
        while end < len(nums):
            if nums[end] == 0:
                skip += 1
            else:
                count += 1
            if skip > 1:
                if nums[start] == 0:
                    skip -= 1
                else:
                    count -= 1
                start += 1
            end += 1
            if count > max_count :
                max_count = count
            print(count)
        return max_count
            
            