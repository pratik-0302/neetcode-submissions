class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ""
        for ch in strs:
            s+= str(len(ch))+"#"+ch
        return s


    def decode(self, s: str) -> List[str]:
        i = 0
        ans = []
        while i < len(s):
            j = i
            while s[j] != "#":
                j+=1
            l = int(s[i:j])
            word = s[j+1:j+1+l]
            ans.append(word)
            i = j+1+l
        return ans

