class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = dict()
        for num in nums:
            if num in seen:
                seen[num]+=1
            else:
                seen[num]=1
        ans = []
        sorteditem = sorted(seen.items(), key = lambda x:x[1], reverse = True)
        for key,v in sorteditem[:k]:
            
            ans.append(key)
        return ans