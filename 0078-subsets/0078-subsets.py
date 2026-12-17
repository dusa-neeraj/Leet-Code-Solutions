
class Solution(object):
    def subsets(self, nums):
        result = []
        path = []

        def backtrack(index):
            # Base condition
            if index == len(nums):
                result.append(path[:])
                return

            # Choice 1: Include current element
            path.append(nums[index])
            backtrack(index + 1)

            # Undo the choice
            path.pop()

            # Choice 2: Skip current element
            backtrack(index + 1)

        backtrack(0)
        return result
