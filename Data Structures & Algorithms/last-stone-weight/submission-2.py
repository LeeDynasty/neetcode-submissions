import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # Set up a max-heap
        heapq.heapify_max(stones)

        while stones:
            if len(stones) == 1:
                return stones[0] 

            max1 = heapq.heappop_max(stones)
            max2 = heapq.heappop_max(stones)

            if max1 == max2:
                continue
            else:
                remaining_diff = max(max1, max2) - min(max1, max2)
                heapq.heappush_max(stones, remaining_diff)

        return 0