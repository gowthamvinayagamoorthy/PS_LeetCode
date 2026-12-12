class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        n=len(nums)
        px=[0]*n
        sx=[0]*n
        px[0]=1
        sx[-1]=1
        
        for i in range(n-1):
            px[i+1]=px[i]*nums[i]
            sx[n-(i+1)-1]=sx[n-(i+1)]*nums[n-(i+1)]
            

        for i in range(n):
            px[i]=px[i]*sx[i]
        return px


        
