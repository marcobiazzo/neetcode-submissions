import numpy as np

class Solution:
    def findMin(self, nums: List[int]) -> int:

        # left = the utmost left value 
        # right = the utmost right value
        # middle_left = the middle left value
        # middle_right = the middle right value 
        # segment = piece of nums that contains the minimum
        # minimum = minimum of the sequence

        # nums = [3,4,5,6,1,2]

        segment = nums
        minimum = nums[0]
        left = 0
        right = len(nums)-1
        i = 0

        while i <= int(np.log2(len(nums)))+1:

            if right-left>3:
                middle_left = int((right-left)/2+left)
                middle_right = int((right-left)/2+left)

                if nums[left] >= nums[middle_left]:
                    right = middle_left
                elif nums[middle_right] >= nums[right]:
                    left = middle_right
                else:
                    minimum = min(nums[left], nums[middle_right])
                    break
                minimum = nums[left] 
                i += 1
            else:
                minimum = min(nums[left:(right+1)])
                i += 1

        return minimum