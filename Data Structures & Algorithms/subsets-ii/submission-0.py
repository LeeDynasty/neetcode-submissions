class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        ret_list = []
        nums.sort()

        def dfs(current_list, used_list, previous_idx):
            nonlocal ret_list

            ret_list.append(current_list.copy())
            previous_num = None
            for i in range(len(nums)):
                
                if not used_list[i] and i > previous_idx and nums[i] != previous_num:
                    current_list.append(nums[i])
                    used_list[i] = True
                    dfs(current_list, used_list, i)
                    current_list.pop()
                    used_list[i] = False
                    previous_num = nums[i]

        dfs([],[False] * len(nums), -1)
        return ret_list
            