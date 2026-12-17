class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        totaltime = 0
        r = max(piles)
        res = r
        while l<=r:
            totaltime = 0
            mid = l+(r-l)//2
            for i in range(len(piles)):
                totaltime += math.ceil(float(piles[i])/mid)
            if totaltime<=h:
                res = mid
                r = mid-1
            else:
                l = mid+1
        return res
