class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = ""
        for letter in s:
            if 'a' <= letter <= 'z' or 'A' <= letter <= 'Z' or '0' <= letter <= '9':
                new_s += letter.lower()
        return new_s[0:len(new_s)//2] == new_s[len(new_s)//2+len(new_s)%2:][::-1]
            