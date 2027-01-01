class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        num1_set = set(nums1)
        num2_set = set(nums2)
        result = []
        distinct = []
        for i in num1_set:
            if i not in num2_set:
                distinct.append(i)
        result.append(distinct)
        distinct = []
        for j in num2_set:
            if j not in num1_set:
                distinct.append(j)
        result.append(distinct)
        return result
