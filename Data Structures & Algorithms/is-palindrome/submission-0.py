class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        strs = ''
        for ch in s:
            if ch.isalnum():
                strs+=ch
        print(strs)
        i = 0
        j = len(strs)-1
        while i<j:
            if strs[i] != strs[j]:
                return False
            i+=1
            j-=1
        return True