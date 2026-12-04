import collections

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = collections.defaultdict(int)

        for num in nums:
            freq_dict[num] += 1

        sorted_freq_dict = dict(sorted(freq_dict.items(), key=lambda x: x[1], reverse=True))
        output_list = list(sorted_freq_dict.keys())

        return output_list[0:k]

