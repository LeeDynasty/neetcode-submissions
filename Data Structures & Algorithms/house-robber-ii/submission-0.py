class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) <= 3:
            return max(nums)

        # Start at index 0
        two_back_0, one_back_0 = nums[0], max(nums[0], nums[1])
        #Start at index 1
        two_back_1, one_back_1 = nums[1], max(nums[1], nums[2])

        current_0 = 0
        for i in range(2, len(nums)-1):
            current_0 = max(one_back_0, two_back_0 + nums[i])
            two_back_0 = one_back_0
            one_back_0 = current_0

        current_1 = 0
        for i in range(3, len(nums)):
            current_1 = max(one_back_1, two_back_1 + nums[i])
            two_back_1 = one_back_1
            one_back_1 = current_1
        
        return max(current_0, current_1)