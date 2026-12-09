class Solution:
    def rob(self, nums: List[int]) -> int:
        n=len(nums)
        memo={}
        def func(i):
            if i>=n:
                return 0
            if i in memo:
                return memo[i]
            memo[i]= max(func(i+2)+nums[i],func(i+1))
            return memo[i]
        return func(0)