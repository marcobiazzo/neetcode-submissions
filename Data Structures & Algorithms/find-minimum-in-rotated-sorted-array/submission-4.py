import numpy as np

class Solution:
    def findMin(self, nums: List[int]) -> int:

        # left = the utmost left value 
        # right = the utmost right value
        # middle_left = the middle left value
        # middle_right = the middle right value 
        # segment = piece of nums that contains the minimum
        # minimum = minimum of the sequence

        # nums = [2,3,4,5,1]

        segment = nums
        minimum = nums[0]
        left = 0
        right = -1
        i = 0

        while i <= int(np.log2(len(nums)))+1:

            if len(segment)>3:
                middle_left = int(len(segment)/2)
                middle_right = int(len(segment)/2)

                if segment[left] >= segment[middle_left]:
                    segment = segment[0:middle_left+1]
                elif segment[middle_right] >= segment[right]:
                    segment = segment[middle_right:]
                else:
                    minimum = min(segment[left], segment[middle_right])
                    break
                minimum = segment[0] 
                i += 1
            else:
                minimum = min(segment)
                i += 1

        return minimum