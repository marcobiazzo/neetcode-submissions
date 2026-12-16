class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        ## example pwwkew

        beg = 0
        length = 0
        cur_length = 0 

        seq_set = set()

        for i, c in enumerate(s): 

            if c not in seq_set: 
                seq_set.add(c)
                cur_length += 1
                length = max(length, cur_length)

            
            elif c in seq_set:
                while c in seq_set:
                    seq_set.remove(s[beg])
                    beg += 1
                
                cur_length = i-beg+1
                length = max(length, cur_length)
                seq_set.add(c)    

        return length    