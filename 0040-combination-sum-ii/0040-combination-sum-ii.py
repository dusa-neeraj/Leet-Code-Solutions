class Solution:
    def combinationSum2(self, candidates, target):
        candidates.sort()
        result = []

        def com(ind, target, D):
            if target == 0:
                result.append(D[:])
                return

            for i in range(ind, len(candidates)):
                if i > ind and candidates[i] == candidates[i - 1]:
                    continue

                if candidates[i] > target:
                    break

                D.append(candidates[i])
                com(i + 1, target - candidates[i], D)
                D.pop()

        com(0, target, [])
        return result