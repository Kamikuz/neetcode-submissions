class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        
        countRef, countCur = [0] * 26, [0] * 26
        for i in range(len(s1)):
            countRef[ord(s1[i]) - ord('a')] += 1
            countCur[ord(s2[i]) - ord('a')] += 1
        
        matches = 0
        for i in range(26):
            matches += (1 if countRef[i] == countCur[i] else 0)

        l = 0
        for r in range(len(s1), len(s2)):
            if matches == 26:
                return True
            
            # right
            index = ord(s2[r]) - ord('a')
            countCur[index] += 1
            if countRef[index] == countCur[index]:
                matches += 1
            elif countCur[index] - countRef[index] == 1:
                matches -= 1

            # left
            index = ord(s2[l]) - ord('a')
            countCur[index] -= 1
            if countRef[index] == countCur[index]:
                matches += 1
            elif countRef[index] - countCur[index] == 1:
                matches -= 1
            l += 1
        return matches == 26