class Solution:
    def search(self, nums: List[int], target: int) -> int:

        # m = index of the middle of the array
        # l = left index of the array
        # r = right index of the array
        # example [3,4,5,6,1,2] target = 1
        
        l = 0
        r = len(nums)-1
        
        while l < r:

            m = (l+r)//2

            # left side is ordered 
            if nums[l]<nums[m]:
                if nums[l]<=target<=nums[m]: # this means that target might be in the left ordered side
                    r = m
                else:
                    l = m+1

            # right side is ordered
            else:
                if nums[m+1]<=target<=nums[r]:
                    l = m+1
                else:
                    r = m
        result = l if nums[l]==target else -1

        return result