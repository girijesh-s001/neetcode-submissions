class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lst = []
        for i in range(len(prices)-1):
            curr_val = prices[i]
            high_val = max(prices[i+1:])
            if curr_val <= high_val :
                lst.append(high_val - curr_val)
        return max(lst) if len(lst)>0 else 0