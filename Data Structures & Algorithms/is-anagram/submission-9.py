class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letter_count_s, letter_count_t = dict(), dict()
        for letter in s:
            letter_count_s[letter] = letter_count_s.get(letter, 0) + 1
        for letter in t:
            letter_count_t[letter] = letter_count_t.get(letter, 0) + 1
        return letter_count_t == letter_count_s