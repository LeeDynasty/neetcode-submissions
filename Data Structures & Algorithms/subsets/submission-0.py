class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subset_list = [[]]

        for num in nums:
            append_list = []
            for subset in subset_list:
                new_subset = subset + [num]
                append_list.append(new_subset)
            subset_list += append_list
        return subset_list


