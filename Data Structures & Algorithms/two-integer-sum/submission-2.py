class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_set = {}

        for idx, value in enumerate(nums):
            complement = target - value
            if complement not in index_set:
                index_set[value] = idx
            else:
                return [index_set[complement], idx]
        
        return []