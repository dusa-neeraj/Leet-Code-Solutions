class Solution(object):
    def removeElement(self, nums, val):
        new_nums = []

        for a in nums:
            if a != val:
                new_nums.append(a)

        k = len(new_nums)
        nums[:k] = new_nums

        return k