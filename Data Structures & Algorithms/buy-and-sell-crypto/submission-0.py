class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        left, right = 0, 1
        max_profit = 0

        while(right < len(prices)):
            print(prices[left], prices[right], prices[right] - prices[left])

            max_profit = max(max_profit, prices[right] - prices[left])

            if prices[right] < prices[left]:
                left = right

            right += 1


        return max_profit

        