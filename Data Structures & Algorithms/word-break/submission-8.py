class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # dp[i]: can the first i letters of s be split into words?
        dp = [False] * (len(s) + 1)
        dp[0] = True                      # zero letters: nothing left to split

        for i in range(1, len(s) + 1):
            for w in wordDict:            # try every word as the LAST one
                start = i - len(w)
                if start >= 0 and dp[start] and s[start:i] == w:
                    dp[i] = True
                    break                 # one way is enough

        return dp[len(s)]