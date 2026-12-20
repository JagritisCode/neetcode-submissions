class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left, right = 0, len(s1) - 1
        freq_s1 = [0] * 26
        freq_s2 = [0] * 26

        for char in s1:
            freq_s1[ord(char) - ord('a')] += 1

        for char in s2[left:right]:
            freq_s2[ord(char) - ord('a')] += 1

        while(right < len(s2)):
            freq_s2[ord(s2[right]) - ord('a')] += 1

            if freq_s1 == freq_s2:
                return True
            
            freq_s2[ord(s2[left]) - ord('a')] -= 1
            left += 1
            right += 1

        return False
            
