class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        # for loop to sweep the vector 
        cur_min = prices[0]
        cur_max = prices[0]

        # temp variables 
        temp_min = prices[0]
        temp_max = prices[0]

        for p in prices: 
            if p > cur_max:
                cur_max = p

            if p < cur_min and p < temp_min :
               temp_min = p

            if p - temp_min > cur_max - cur_min:

                cur_min = temp_min
                cur_max = p

        return cur_max - cur_min