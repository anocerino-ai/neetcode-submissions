class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Naive approach is to use backtracking -- > Pattern choose-explore-unchoose
        memo = {}
        
        def backtracking(i: int, canBuy: bool) -> int:
            """
            Return maxprofit releted to list of prices starting from day i and with state canBuy
            """

            # Base Case
            if i == len(prices): return 0
            
            if (i, canBuy) in memo:
                return memo[(i, canBuy)]
            # Don't perform any action
            max_profit = backtracking(i+1, canBuy)

            # Perform the action based on the state
            if canBuy:
                # Buy
                max_profit = max(max_profit, - prices[i] + backtracking(i+1, False))
            else:
                # Sell
                max_profit = max(max_profit, prices[i] + backtracking(i+1, True))
            
            memo[(i, canBuy)] = max_profit
            return max_profit
        
        return backtracking(0, True)