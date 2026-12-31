class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        alt = [0]
        for i in range (len(gain)):
            alt.append(gain[i] + alt[i])
        return max(alt)