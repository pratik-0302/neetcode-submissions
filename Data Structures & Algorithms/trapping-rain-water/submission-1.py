class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        lmax = [0]*len(height)
        lmax[0] = height[0]
        rmax = [0]*len(height)
        rmax[n-1] = height[n-1]
        for i in range(1,len(height)):
            

            lmax[i] = max(lmax[i-1],height[i])
        for i in range(len(height)-2,-1,-1):
            
            rmax[i] = max(rmax[i+1],height[i])
        ans  = 0
        for i in range(len(height)):
            c = min(lmax[i],rmax[i])
            ans+= c-height[i]
        return ans