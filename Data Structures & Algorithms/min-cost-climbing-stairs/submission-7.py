class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:

        if (len(cost) <=2):
            return min(cost)

        curr_cost = 0
        two_back, one_back = cost[0], cost[1]

        for i in range(2, len(cost)):
            curr_cost = cost[i] + min(two_back, one_back)
            two_back  = one_back
            one_back = curr_cost
        
        return min(one_back, two_back)