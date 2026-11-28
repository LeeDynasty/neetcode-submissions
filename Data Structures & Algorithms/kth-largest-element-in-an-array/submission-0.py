import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        if len(nums) < 1:
            return None

        heapq.heapify_max(nums)

        max = None
        for i in range(k):
            max = heapq.heappop_max(nums)
        
        return max