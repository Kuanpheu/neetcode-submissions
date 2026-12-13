class Solution:
    def isPalindrome(self, s: str) -> bool:
        text = ""
        for character in s:
            if character.isalnum():
                text += character.lower()
        return text == text[::-1]