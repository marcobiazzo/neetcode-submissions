class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        # l = lenght of nums
        # max_length = the length of the longest sequence so far 
        # cur_length = the lenght of the current sequence being evaluated
        # i = current unique number being evaluated
        # start_num = starting number of the current sequence   
        # c = current number evaluated 

        # loop set {2, 20, 4, 10, 3, 5}

        # let's remove the duplicates first - we loop over the set that is much cleaner
        s = set(nums) 
        max_length = 0
        for i in s:
            c = i
            if i-1 in s:
                continue
            else:
                cur_length = 1
                start_num = i
                while c+1 in s:
                    c += 1
                    cur_length += 1
                max_length = max(cur_length, max_length)

        return max_length