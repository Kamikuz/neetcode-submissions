class Solution:
    def isValid(self, s: str) -> bool:
        tmp = []
        maps = {
            "}": "{",
            ")": "(",
            "]": "[",
        }

        for c in s:
            if c in maps:
                if len(tmp) and maps[c] == tmp[-1]:
                    tmp.pop()
                else:
                    return False
            else:
                tmp.append(c)
        
        return len(tmp) == 0

            
