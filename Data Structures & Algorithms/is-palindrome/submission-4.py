class Solution:
    def isPalindrome(self, s: str) -> bool:
        new_s = ""
        for letter in s:
            if 65 <= ord(letter) <= 90 or 97 <= ord(letter) <= 120 or 48 <= ord(letter) <= 57:
                new_s += letter.lower()
        print(new_s)
        print(new_s[0:len(new_s)//2], new_s[len(new_s)//2+len(new_s)%2:][::-1])
        return new_s[0:len(new_s)//2] == new_s[len(new_s)//2+len(new_s)%2:][::-1]
            