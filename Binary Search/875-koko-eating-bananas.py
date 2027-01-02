import math
class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        lo, hi = 1, max(piles)
        index = 0
        remaining_hours = h
        while lo < hi:
            mid = (lo + hi)//2
            if piles[index] <= mid:
                remaining_hours -= 1
            else:
                remaining_hours -= math.ceil(piles[index] / mid)
            index += 1
            if index == len(piles):
                index = 0
                if remaining_hours < 0:
                    lo = mid + 1
                else:
                    hi = mid
                remaining_hours = h
        return lo
