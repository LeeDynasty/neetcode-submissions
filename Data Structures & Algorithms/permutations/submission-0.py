class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        ret_list = []

        def dfs(current_list, pick_list: List[bool]):
            nonlocal ret_list

            if len(current_list) == len(nums):
                ret_list.append(current_list.copy())
                return
            
            for i, num in enumerate(nums):
                if pick_list[i]:
                    current_list.append(nums[i])
                    pick_list[i] = False
                    dfs(current_list, pick_list)
                    current_list.pop()
                    pick_list[i] = True
            

        dfs([], [True] * len(nums))
        return ret_list
            