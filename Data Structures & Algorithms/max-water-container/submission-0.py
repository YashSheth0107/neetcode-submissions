class Solution:
    def maxArea(self, heights: List[int]) -> int:
        vol = 0
        left = 0
        right = len(heights)-1
        while left < right:
            width = right - left
            height = min(heights[left], heights[right])
            area = width*height
            vol = max(area, vol)
            if heights[left]<heights[right]:
                left += 1
            else:
                right -= 1
        return vol

# \2, 2\, 2
# vol = 4
# left = 0
# right = 1
# width = 2
# height = 2
# area = 4
