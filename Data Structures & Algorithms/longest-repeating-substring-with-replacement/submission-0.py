class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        left, right, max_length = 0, 0, 0
        freq_dict = collections.defaultdict(int)

        while(right < len(s)):
            freq_dict[s[right]] += 1
            cur_length = (right - left) + 1
            most_freq_letter = max(freq_dict.values())

            if cur_length - most_freq_letter <= k:
                max_length = max(max_length, cur_length)
            else:
                freq_dict[s[left]] -= 1
                left += 1
            right += 1

        return max_length

