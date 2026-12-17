class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        ans=[]
        temp=[]
        def rec(i,total):
            if total==target:
                ans.append(temp[:])
                return
            if total>target or i>=len(nums):
                return 
            temp.append(nums[i])
            rec(i,total+nums[i])
            temp.pop()
            rec(i+1,total)
            return 
        rec(0,0)
        return ans