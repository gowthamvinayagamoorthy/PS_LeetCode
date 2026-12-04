class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        n=len(matrix)
        dp=[[0]*n for _ in range(n)]
        
        for i in range(n):
            for j in range(n):
                if i==0:
                    dp[i][j]=matrix[i][j]
                else:
                    if j>0:
                        l=dp[i-1][j-1]
                    else:
                        l=float('inf')
                    if j<n-1:
                        r=dp[i-1][j+1]
                    else:
                        r=float('inf')
                    up=dp[i-1][j]
                    dp[i][j]=matrix[i][j]+min(up,l,r)
            
        return min(dp[-1])
            