class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n=len(nums)
        
        pfx=[0]*n
        pfx[0]=1
        sfx=[0]*n
        sfx[-1]=1
        
        for i in range(n-1):
            if nums[i+1]>=nums[i]:
                
                pfx[i+1]=pfx[i]+1
            else:
                pfx[i+1]=1

            if nums[((n-1)-i)-1]<=nums[(n-1)-i]:

                sfx[((n-1)-i)-1]=sfx[(n-1)-i]+1
            else:
                sfx[((n-1)-i)-1]=1
            
        
        mx=max((pfx))
        
        
        for i in range(n):
            if i==0:
                if n>1:
                    mx=max(mx,sfx[i+1]+1)
            elif i==n-1:
                
                    mx=max(mx,pfx[i-1]+1)
            
            
            else:
                 
            
                mx=max(pfx[i-1]+1,sfx[i+1]+1,mx)
                if nums[i-1]<=nums[i+1]:
                    mx=max(mx,pfx[i-1]+sfx[i+1]+1)
                
        print(pfx,sfx)
        
        return (min(mx,n))
