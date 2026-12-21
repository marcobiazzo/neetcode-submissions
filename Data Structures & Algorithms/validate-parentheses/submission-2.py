class Solution:
    def isValid(self, s: str) -> bool:

        # We are aiming at O(n) time and O(n) space. The idea is that we got through the string
        # and add parenthesis as they open
        # example 1 - we add an open square to the list and then when the close square comes we pop that off and if we find ourselves in the end with an empty list it means the string is valid 

        # example 3: if we find parenthesis that don't match we just return false 

        # dic = dictionary that maps each opening parenthesis to the relative closing one
        # l = stack of valida parenthesis 

        d = {"(":')', '[':']', '{':'}'}
        l = []

        for p in s:
            if p in d:
                l.append(p)
            elif len(l)!= 0 and p == d[l[-1]]:
                l.pop()
            else:
                return False

        return True if len(l)==0 else False     