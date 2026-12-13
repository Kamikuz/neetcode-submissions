class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        table = defaultdict(list)

        for i, word in enumerate(strs):
            _key = [0] * 26
            for c in word:
                _key[ord(c) - ord('a')] += 1
            table[tuple(_key)].append(word)
        
        return list(table.values())