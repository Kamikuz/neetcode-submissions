class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for s in strs:
            encoded += str(len(s)) + "#" + s
        return encoded
        

    def decode(self, s: str) -> List[str]:
        encoded = s
        res = []
        while encoded != "":
            c = ""
            while True:
                cur = encoded[0]
                if cur == '#':
                    encoded = encoded[1:]
                    break;
                c += cur
                encoded = encoded[1:]
            word = ""
            for i in range(int(c)):
                word += encoded[0]
                encoded = encoded[1:]
            res.append(word)
        return res