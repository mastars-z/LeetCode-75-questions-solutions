class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        output = [0 for i in range (len(spells))]
        potions.sort()
        lo, hi = 0, len(potions)
        index = 0
        count = 0
        while lo < hi and index < len(spells):
            mid = (lo + hi)//2
            if potions[mid] * spells[index] >= success:
                hi = mid
            else:
                lo = mid + 1
            if lo == hi:
                    count = len(potions) - lo
                    output[index] = count
                    index += 1
                    lo, hi = 0, len(potions)
                    count = 0
        return output
