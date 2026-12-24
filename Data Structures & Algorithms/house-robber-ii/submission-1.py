class Solution:

    def __init__(self):
        self.d = {}

    def straight_line_max(self, nums, i): # find the max for a straight line

        if i == 0:
            self.d[i] = nums[0]
            return self.d[i]
        if i == 1:
            self.d[i] = max(nums[0], nums[1])
            return self.d[i]
        else:
            if i not in self.d:
                self.d[i] = max(self.straight_line_max(nums, i-1), self.straight_line_max(nums, i-2) + nums[i])
            return self.d[i]

    def rob(self, nums: List[int]) -> int:
        
        # nums = [2,9,8,3,6]
        # 
        # i current index considering to rob the houses before i i included 

        # v[i] = the maximum value robbed in the houses up until i-th i included

        # take it for later the problem if the shared d when we are evaluating the case3 and 4

        if len(nums)==1:
            return nums[0]
        

        ml = self.straight_line_max(nums, len(nums)-2)
        self.d={}
        new_vec = nums[1:len(nums)]
        mr = self.straight_line_max(new_vec, len(new_vec)-1)

        return max(ml, mr)