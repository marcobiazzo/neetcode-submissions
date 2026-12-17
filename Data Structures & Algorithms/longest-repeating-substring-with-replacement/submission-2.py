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
        for c in s:
            cur_seq += c
            count[c] += 1
            if len(cur_seq)-max(count.values())>k:
                count[cur_seq[0]] -= 1
                cur_seq = cur_seq[1:]
            l_f = max(len(cur_seq), l_f)
        return l_f      