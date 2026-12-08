class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = ""
        for letter in s:
            if 'a' <= letter <= 'z' or 'A' <= letter <= 'Z' or '0' <= letter <= '9':
                new_s += letter.lower()
        for i, x in [(new_s, new_s[::-1])]:
            if i != x:
                return False
        return True