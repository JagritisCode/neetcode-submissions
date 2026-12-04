class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letter_count = collections.defaultdict(int)

        if len(s) != len(t):
            return False
        else:
            for letter in s:
                letter_count[letter] += 1
            print(letter_count)

            for letter in t:
                letter_count[letter] -= 1  
            print(letter_count)

        for value in letter_count.values():
            if value != 0:
                return False
        else: 
            return True