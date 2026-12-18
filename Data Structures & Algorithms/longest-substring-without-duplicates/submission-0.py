class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        substr_set = set()
        left, right, count = 0, 0, 0

        while(right < len(s)):
            if s[right] not in substr_set:
                substr_set.add(s[right])
                count = max(count, (len(s[left:right]) + 1))
                right += 1
            else:
                substr_set.remove(s[left])
                left += 1
        return count
