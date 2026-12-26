class Solution:
    def maxArea(self, heights: List[int]) -> int:
        curr_area = 0
        max_area = 0

        left = 0
        right = len(heights) - 1

        while left < right:
            width = right - left
            height = min(heights[right], heights[left])
            curr_area = height * width
            max_area = max(max_area, curr_area)
            
            if heights[left] < heights[right]:
                left += 1

            else:
                right -= 1

        return max_area