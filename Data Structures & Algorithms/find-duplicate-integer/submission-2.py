class Solution:
    def findDuplicate(self, nums: list[int]) -> int:

        # Phase 1: Find the meeting point
        slow1 = fast = 0

        while True:
            slow1 = nums[slow1]
            fast = nums[nums[fast]]

            if slow1 == fast:
                break

        # Phase 2: Find the cycle entrance
        slow2 = 0

        while slow2 != slow1:
            slow2 = nums[slow2]
            slow1 = nums[slow1]

        return slow2