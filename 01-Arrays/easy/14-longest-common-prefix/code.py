class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        result = ""
        valid = True

        for i in range(len(strs[0])):
            char = strs[0][i]
            for word in strs:
                if i < len(word) and char == word[i]:
                    pass
                else:
                    valid = False
                    break
            if valid == False:
                break

            result = result + f"{char}"
        return result