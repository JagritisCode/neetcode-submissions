class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums_set = set(nums)
        max_seq_length = 0

        for num in nums_set:            
            if num - 1 not in nums_set:            
                count = 0
                while(num + count) in nums_set:
                    count += 1
                max_seq_length = max(max_seq_length, count)
            
        return max_seq_length




        
    

        
