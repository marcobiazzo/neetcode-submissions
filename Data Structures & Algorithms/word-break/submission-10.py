class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        # dp[i] where i is the i-th letter - i would image ir as the "best match" given the dictionary words 

        # scriviamo prima la versione ricorsiva con memoization

        # thsi function for a certain index i tells us if the substring up until that point can be formed with the words            in         wordDic - i would like to pass the value for the index as well 

        memo = {}


        def can(i, subs):
            
            if i == 0:
                return True 
            for w in wordDict:
                # we want to check if the substring up until index i is in the dic
                # we loop over all the words and if removing one we have dp[i-len(w)]= True we return true for that element
                if len(subs) < len(w):
                    continue

                if len(subs)-len(w) in memo:
                    resto = memo[len(subs)-len(w)]
                else:
                    resto = can(len(subs)-len(w), subs[:len(subs)-len(w)])
                
                if subs[len(subs)-len(w):i] in wordDict and resto ==True:
                    memo[i] = True
                    return memo[i]

            memo[i] = False 
            return memo[i]

        return can(len(s), s)


