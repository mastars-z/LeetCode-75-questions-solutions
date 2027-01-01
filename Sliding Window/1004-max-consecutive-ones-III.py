class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        start , end = 0 , 0
        count = 0
        max_count = 0
        while end < len(nums) and start < len(nums):
            if nums[end] == 1:
                count += 1
                end += 1
            else:
                if k > 0:
                    count += 1
                    k -= 1
                    end += 1
                else: 
                    if nums[start] == 1:
                        start += 1  
                        count -= 1
                    else:
                        start += 1
                        k += 1
                        count -= 1  
            if count > max_count:
                max_count = count
        return max_count
