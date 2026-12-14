class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = dict()
        for num in nums:
            if num in seen:
                seen[num]+=1
            else:
                seen[num] = 1
        sortednum = sorted(seen.items() ,key=lambda x:x[1],reverse = True)
        ans = []
        for ke,v in sortednum[:k]:
            ans.append(ke)
        return ans
