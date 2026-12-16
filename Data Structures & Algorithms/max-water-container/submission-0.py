class Solution:
    def maxArea(self, heights: List[int]) -> int:
        ## example heights = [1,7,2,5,4,7,3,6]
        max_area = 0
        left_col_idx = 0
        right_col_idx = len(heights)-1

        max_area = min(heights[left_col_idx], heights[right_col_idx]) * (right_col_idx - left_col_idx) # current area
        
        while left_col_idx < right_col_idx:

            if heights[left_col_idx] >= heights[right_col_idx]:
                right_col_idx -=  1
                water_height = min(heights[left_col_idx], heights[right_col_idx])
                max_area = max(max_area, water_height * (right_col_idx-left_col_idx))

            elif heights[left_col_idx] <= heights[right_col_idx]:
                left_col_idx += 1
                water_height = min(heights[left_col_idx], heights[right_col_idx])
                max_area = max(max_area, water_height * (right_col_idx-left_col_idx))

        return max_area