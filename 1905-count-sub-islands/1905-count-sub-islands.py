class Solution:
    def countSubIslands(self, grid1: list[list[int]], grid2: list[list[int]]) -> int:
        
        visi=set()
        n=len(grid2)
        m=len(grid2[0])

        def dfs(x,y,g,s):
            if x<0 or y<0 or y>=m or x>=n or g[x][y]==0 or (x,y) in visi:
                return
            visi.add((x,y))
            s.add((x,y))
            dfs(x+1,y,g,s)
            dfs(x-1,y,g,s)
            dfs(x,y+1,g,s)
            dfs(x,y-1,g,s)

        res=[]
        for i in range(n):
            for j in range(m):

                if (i,j) not in visi and grid2[i][j]==1:
                    k=set()
                    dfs(i,j,grid2,k)
                    res.append(k)

        c=0
        for isl in res:
            v=True
            for a,b in isl:
                if grid1[a][b]==0:
                    v=False
                    break
            if v:
                c+=1
        return c


        

