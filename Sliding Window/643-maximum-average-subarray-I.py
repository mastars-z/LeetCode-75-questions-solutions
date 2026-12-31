class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        if k == 0:
            return 0
        if k == 1:
            return max(nums)
        start = 0
        end = k
        slide_sum = sum(nums[start: end])
        max_avg = slide_sum / k
        while end < len(nums)  and start < end:
            new_slide_sum = slide_sum + nums[end] - nums[start] 
            slide_sum = new_slide_sum 
            new_avg = new_slide_sum / k
            if new_avg > max_avg:
                max_avg = new_avg
            start += 1
            end += 1
            continue
            
        return max_avg