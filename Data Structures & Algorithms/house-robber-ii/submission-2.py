class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums)==1:
            return nums[0]
        memo={}
        def func(i,n):
            if i>=n:
                return 0
            if i in memo:
                return memo[i]
            memo[i]=max(func(i+1,n),func(i+2,n)+nums[i])
            return memo[i]
        ans1=func(0,len(nums)-1)
        memo.clear()
        ans2=func(1,len(nums))
        return max(ans1,ans2)