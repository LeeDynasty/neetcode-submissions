class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        ret_list = []

        def dfs(i, currentList, total):
            if i>=len(nums) or total > target:
                return
            elif total == target:
                ret_list.append(currentList.copy())
                return
            
            currentList.append(nums[i])
            dfs(i, currentList, total + nums[i])
            currentList.pop()
            dfs(i+1, currentList, total)

        dfs(0, [], 0)
        return ret_list
        