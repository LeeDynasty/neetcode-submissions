class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ret_list = []
        nums.sort()

        def dfs(current_list, previous_idx):
            nonlocal ret_list

            ret_list.append(current_list.copy())
            previous_num = None
            for i in range(len(nums)):
                if i > previous_idx and nums[i] != previous_num:
                    current_list.append(nums[i])
                    dfs(current_list, i)
                    current_list.pop()
                    previous_num = nums[i]

        dfs([], -1)
        return ret_list
            