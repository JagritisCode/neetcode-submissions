import collections

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = collections.defaultdict(int)
        output_list = [[] for _ in range(len(nums) + 1)]
        final_list = []

        for num in nums:
            freq_dict[num] += 1 
        
        for key, value in freq_dict.items():
            output_list[value].append(key)
        
        for index in range(len(output_list)-1, -1, -1):
            for element in output_list[index]:
                final_list.append(element)
                k-=1

                if k == 0:
                    return final_list








