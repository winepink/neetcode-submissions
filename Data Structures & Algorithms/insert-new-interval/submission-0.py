class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        st,end=newInterval
        ans=[]
        inserted=False
        for i,j in intervals:
            if j<st:
                ans.append([i,j])
            elif i>end:
                if not inserted:
                    ans.append([st,end])
                    inserted=True
                ans.append([i,j])
            else:
                st=min(st,i)
                end=max(end,j)
        if not inserted:
            ans.append([st,end])
        return ans


        
            