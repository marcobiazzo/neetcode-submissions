class Solution:

    def __init__(self):
        self.d = {}

    def climbStairs(self, n: int) -> int:

        # n is our number of steps
        if n in self.d:
            return self.d[n]

        if n == 1:
            self.d[n]=1
            return self.d[n]
        elif n == 0:
            self.d[n]=1
            return self.d[n]
        
        self.d.setdefault(n-1, self.climbStairs(n-1))
        self.d.setdefault(n-2, self.climbStairs(n-2))

        return self.d[n-1] + self.d[n-2]       