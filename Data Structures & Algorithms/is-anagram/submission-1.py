class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letter_count = collections.defaultdict(int)

        if len(s) != len(t):
            return False
        
        for letter in s:
            letter_count[letter] += 1

        for letter in t:
            letter_count[letter] -= 1  
            if letter_count[letter] < 0:
                return False

        return True