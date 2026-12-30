import math
class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        output = []
        index = 0
        prod1 = 1
        prod2 = 1
        while index < len(nums):
            output.append(prod1)
            prod1 *= nums[index]
            index += 1
        print(output)
        index -= 1
        while index > -1:
            output[index] *= prod2
            prod2 *= nums[index]
            index -= 1 
        return output
