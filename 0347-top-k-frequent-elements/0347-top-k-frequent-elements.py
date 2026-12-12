class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
       
        d={}
        c=0
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        
        h=dict(sorted(d.items(),key=lambda x:x[1],reverse=True))
        return list(h.keys())[:k]
        

