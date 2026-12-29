class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        # The idea is to sort the lower bound 

        # The first thing to do is to sort the intervals by lower bound and tie by upper bound 

        # we have intervals.sort()

        # sort the input

        intervals.sort()

        # loop over the input 

        n = len(intervals)

         # our interval is a list with only 2 elements, i is an index of the current interval for i, interval in enumerate(intervals) and i < n :

            # we want to check if the upper bound of interval i is greater than the lower bound of interval i+1

            # we need to set another index j, that is the index that goes one until we find an overlap

        res = []

        for interval in intervals:

            if len(res)!=0 and res[-1][1]>= interval[0]:
                
                res[-1][1] = max(res[-1][1], interval[1])

            else:
                res.append(interval)

        return res
