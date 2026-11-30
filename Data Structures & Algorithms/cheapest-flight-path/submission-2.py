class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        prices = [float('inf')] * n

        prices[src] = 0

        for i in range(k+1):
            temprices = prices.copy()

            for s, d, p in flights:
                if prices[s] == float('inf'):
                    continue

                if prices[s]+p < temprices[d]:
                    temprices[d] = prices[s]+p


            prices = temprices

        if prices[dst] == float('inf'):
            return -1


        return prices[dst]




