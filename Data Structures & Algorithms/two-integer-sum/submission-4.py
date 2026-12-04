class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        check = collections.defaultdict(int)
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in check:
                return [check[diff], i]
            else:
                check[nums[i]] = i
