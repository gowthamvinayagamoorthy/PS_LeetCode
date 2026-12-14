class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        
        n=len(grid)
        m=len(grid[0])
        dp1=[[0]*m for _ in range(n)]
        dp2=[[0]*m for _ in range(n)]
    
        for i in range(n):
            for j in range(m):
                if grid[i][j]==1:
                    dp1[i][j]=1
                    dp2[i][j]=1

        
        for i in range(n-2,-1,-1):
            
            for j in range(m-1):
                
                    if grid[i][j]==1 and j-1>=0 and j+1<m:
                        
                        dp1[i][j]=min(dp1[i+1][j-1],dp1[i+1][j+1],dp1[i+1][j])+1    
        for i in range(1,n):
        
            for j in range(1,m-1):
            
                if grid[i][j]==1 and j-1>=0 and j+1<m :
                    
                    dp2[i][j]=min(dp2[i-1][j-1],dp2[i-1][j+1],dp2[i-1][j])+1
    
        c=0  
        for i in range(n):
            
            for j in range(m):
                if dp1[i][j]>1:
                    c+=dp1[i][j]-1
                if dp2[i][j]>1:
                    c+=dp2[i][j]-1
        return c

