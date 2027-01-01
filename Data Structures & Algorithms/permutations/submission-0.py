class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:

        def perm(i):
            if i == len(nums):
                return [[]]
            
            subset = perm(i+1)
            res = []

            for sub in subset:
                for j in range(len(sub) + 1):
                    sub_copy = sub.copy()
                    sub_copy.insert(j, nums[i])
                    res.append(sub_copy)

            return res
                
        return perm(0)
