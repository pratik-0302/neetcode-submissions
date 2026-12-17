class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        len 
        freq1 = dict()
        freq2 = dict()
        for i in range(len(s1)):
            freq1[s1[i]] = freq1.get(s1[i],0)+1
        k = len(s1)
        for i in range(len(s2)):
            freq2[s2[i]] = freq2.get(s2[i],0)+1
            if i >=k:
                left = s2[i-k]
                freq2[left]-=1
                if freq2[left] ==0:
                    del freq2[left]
            if freq1 == freq2:
                    return True
        return False