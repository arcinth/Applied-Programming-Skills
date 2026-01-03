class Solution(object):
    def maxProfit(self, prices):
        n=len(prices)
        min_value=prices[0]
        max_diff=0
        for i in range(1,n):
            if prices[i]<min_value:
                min_value=prices[i]
                
                
            else:
                if prices[i]-min_value>=max_diff:
                    max_diff=prices[i]-min_value
        return max_diff









        