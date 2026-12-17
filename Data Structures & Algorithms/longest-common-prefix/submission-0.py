class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        min_len = len(strs[0])
        for i in range(len(strs)):
            if len(strs[i]) < min_len:
                min_len = len(strs[i])
        print("min len est : ", min_len)
        prefix = ""
        for n in range(min_len):
            for i in range(len(strs)):
                if i == 0:
                    temp = strs[i][n]
                if temp != strs[i][n]:
                    temp = ""
            if temp == "":
                break
            prefix += temp 
        return prefix