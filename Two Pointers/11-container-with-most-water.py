class Solution:
    def maxArea(self, height: list[int]) -> int:
            left , right = 0, len(height) - 1
            width = right - left
            h = min(height[left], height[right])
            best_area = width * h
            while left < right:
                if height[left] < height[right]:
                    left += 1
                else:
                    right -= 1
                w = right - left
                h = min(height[left], height[right])
                a = w * h
                if a > best_area:
                    best_area = a
                continue
            return best_area