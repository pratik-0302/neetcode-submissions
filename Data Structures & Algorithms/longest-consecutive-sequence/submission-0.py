class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        maxi = 0
        for num in seen:
            if (num-1) not in seen:
                x = num
                count = 1
                while x+1 in seen:
                    x+=1
                    count+=1
                maxi = max(count,maxi)
        return maxi