class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        verif_s = dict()
        verif_t = dict()
        for letter_s in s:
            verif_s[letter_s] = verif_s.get(letter_s, 0) + 1
        for letter_t in t:
            verif_t[letter_t] = verif_t.get(letter_t, 0) + 1
        if verif_t == verif_s:
            return True
        return False
