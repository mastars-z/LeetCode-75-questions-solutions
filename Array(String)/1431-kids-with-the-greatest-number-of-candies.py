class Solution(object):
    def kidsWithCandies(self, candies, extraCandies):
        """
        :type candies: List[int]
        :type extraCandies: int
        :rtype: List[bool]
        """
        # Find the highest number of candies any kid currently has
        maxValue = max(candies)
        result = []
        # Check each kid to see if giving them all extraCandies reaches the maximum
        for i in range(len(candies)):
            if(candies[i] + extraCandies >= maxValue):
                result.append(True)
            else:
                result.append(False)
        return result


        