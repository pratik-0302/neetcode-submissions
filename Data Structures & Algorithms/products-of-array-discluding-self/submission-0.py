class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre = 1
        succ = 1
        ans = [1]*len(nums)
        for i in range(1,len(nums)):
            pre = pre*nums[i-1]
            ans[i] = pre
        for i in range(len(nums)-2,-1,-1):
            succ = succ*nums[i+1]
            ans[i] = ans[i]*succ
        return ans
        