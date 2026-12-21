class Solution:
    def combinationSum(self, candidates, target):
        result = []

        def com(ind, target, D):
            if target == 0:
                result.append(D[:])
                return

            if ind == len(candidates):
                return

            if candidates[ind] <= target:
                D.append(candidates[ind])
                com(ind, target - candidates[ind], D)
                D.pop()

            com(ind + 1, target, D)

        com(0, target, [])
        return result