class Solution:
    def maxProfit(self, prices: List[int]) -> int: 
        sell = 0 
        diffrence = []
        buy=prices[0]
        last=prices[len(prices)-1]
        for i, cur in enumerate(prices[:-1]):
            nxt = prices[i + 1]
            if cur > nxt:
                sell = cur
                diffrence.append(sell- buy)
                buy = nxt
            elif i == len(prices)-2:
                diffrence.append(last-buy)
        return sum(diffrence)
            

