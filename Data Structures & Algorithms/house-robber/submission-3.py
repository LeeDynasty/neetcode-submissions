class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) <= 2:
            return max(nums)
        
        curr_house = 0
        two_back, one_back = nums[0], max(nums[0],nums[1])

        for i in range(2, len(nums)):
            curr_house = max(nums[i] + two_back, one_back)
            two_back = one_back
            one_back = curr_house

        return max(one_back, two_back)