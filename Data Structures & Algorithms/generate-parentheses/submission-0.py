class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ret_list = []

        def recurse(curr_string, open_n, close_n):
            nonlocal ret_list

            if open_n == close_n == n:
                ret_list.append(curr_string)

            if open_n < n:
                recurse(curr_string + '(', open_n + 1, close_n)
            if close_n < open_n:
                recurse(curr_string + ')', open_n, close_n + 1)

        recurse("", 0, 0)
        return ret_list