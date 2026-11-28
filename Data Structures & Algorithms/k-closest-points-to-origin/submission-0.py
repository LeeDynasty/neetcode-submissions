import math
import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        sorted_points = []
        heapq.heapify(sorted_points)

        for point in points:
            x, y = point

            distance = math.sqrt(x**2 + y**2)
            heapq.heappush(sorted_points, [distance, point])

        ret_list = []

        for i in range(k):
            cur_min = heapq.heappop(sorted_points)
            ret_list.append(cur_min[1])    
        return ret_list