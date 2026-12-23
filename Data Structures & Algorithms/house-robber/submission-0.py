class Solution:

    def __init__(self):
        self.d = {}

    # In this function we compute the maximum of the robbing value at index i, i included recursively
    def robbing_value(self, i, nums: List[int]):

        if i in self.d:
            return self.d[i]

        if i == 0:
            self.d[i] = nums[i]
            return self.d[i]
        if i == 1:
            self.d[i] = max(nums[0], nums[1])
            return self.d[i]

        self.d.setdefault(i, max(self.robbing_value(i-1, nums), self.robbing_value(i-2, nums)+nums[i]))

        # this maximum value robbed until i included
        return self.d[i]

    def rob(self, nums: List[int]) -> int:

        # v[i] = value of the max sequence robbed until i - i not necessarily included
        # v[i+1] = f(v[i-1]) and we also notice that v[i+2] = f(v[i]) 

        # v[i] = max(v[i-1], v[i-2] + nums[i])

        # example nums = [1,1,3,3]
        return self.robbing_value(len(nums)-1, nums)