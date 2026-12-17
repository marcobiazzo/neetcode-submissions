class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        # num = number of elements of letter that appears the most
        # l_s = length of s
        # l_f = lenght of the final sequence
        # seq_cur_len = lenght of the current sequence
        # cur_beg = current index of the beginning of the current substring
        # cur_seq = string with the current sequence

        # example 1: AABABBA 

        # example 2: ABCD k = 1

        cur_beg = 0 
        cur_seq = ''
        l_f = 1
        count = Counter(cur_seq)
        for i, c in enumerate(s):
            count[c] += 1
            if (i-cur_beg+1)-max(count.values())>k:
                count[s[cur_beg]] -= 1
                cur_beg += 1
            l_f = max(i-cur_beg+1, l_f)
            
        return l_f      