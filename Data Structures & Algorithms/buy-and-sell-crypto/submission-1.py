class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # res = 0

        # for i in range(len(prices)):
        #     buy = prices[i]

        #     for j in range (i+1,len(prices)):
        #         sell = prices[j]
        #         profit = sell - buy

        #         soln = max(res,profit)

        # return soln

        l,r = 0, 1
        maxP = 0

        while r < len(prices):

            if  prices[l] < prices[r]:
                prof = prices[r]- prices[l]
                maxP=max(maxP,prof)

            else :
                # prices[r],prices[l] = prices[l],prices[r] 
                # prof = (prices[l]- prices[r])--This mine alos works .Hehehe

                # r += 1
                # maxP=max(maxP,prof)
                l = r
            r += 1
        return maxP

