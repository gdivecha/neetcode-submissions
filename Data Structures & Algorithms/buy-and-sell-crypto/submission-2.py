class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Expectations:
        # - Requirements:
        #   - Given int array prices wher eprices[i] = price of NeetCoin on ith day
        #   - Choose single day to buy and different day in future to sell
        #   - Return max proift achievable
        #   - No transactions is possibel so profit = 0
        # - Sample:
        #   - e.g. prices = [10,1,5,6,7,1]
        #     - Lowest = 1
        #     - Highest in the future after 1 = 7
        # - Constraints:
        #   - 1 <= prices.length <= 100
        #   - 0 <= prices[i] <= 100
        
        # Approach:
        # - Brute force:
        #   - An int var called highestProfit = 0
        #   - Iterate through each number in prices:
        #     - An int var called currentHighestProfit = 0
        #     - Per number, iterate through the rest of the prices array to 
        #       the right of it and find the currentHighestProfit that way
        #     - If currentHighestProfit > highestProfit, then 
        #       highestProfit = currentHighestProfit
        #   - Complexity:
        #     - Time = O(N!) which would be terrible when prices.length = 100
        #     - Space = O(1)
        # - Optimized Approach:
        #   - highestProfitPossible = 0
        #   - If prices len = 1:
        #     - Return highestProfitPossible
        #   - currentLowest = prices[0] or the first element
        #   - Iterate through price in prices starting from 1 (2nd element) to last element:
        #     - If price < currentLowest:
        #       - currentLowest = price
        #     - Otherwise:
        #       - currentProfit = price - currentLowest
        #       - highestProfitPossible = max(highestProfitPossible, currentProfit)
        #   - Return highestProfitPossible
        #   - Compelxity:
        #     - Time = O(N) because 1 sweep through prices
        #     - Space = O(1) because single variables

        highestProfitPossible = 0
        if len(prices) == 1:
            return highestProfitPossible
        
        currentLowest = prices[0]
        for i in range(1,len(prices)):
            if prices[i] < currentLowest:
                currentLowest = prices[i]
            else:
                currentProfit = prices[i] - currentLowest
                highestProfitPossible = max(highestProfitPossible, currentProfit)
        
        return highestProfitPossible