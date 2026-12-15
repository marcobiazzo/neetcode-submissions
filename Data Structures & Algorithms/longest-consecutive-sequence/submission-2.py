class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        s = set(nums) # we create a set with unique values to check
        l = 0 if len(nums)==0 else 1        # initialize the value of the length

        for i in range(len(nums)):
            
            if nums[i]-1 in s:
                continue
            j = 1
            while nums[i]+j in s:
                l = max(l, j+1)
                j += 1

        return l