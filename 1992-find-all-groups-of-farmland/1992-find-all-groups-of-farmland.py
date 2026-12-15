class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        from collections import deque
        q=deque()
        d=[(0,1),(1,0)]
        visi=set()
        n=len(land)
        ans=[]
        mx=0
        my=0
    

        m=len(land[0])
        for i in range(n):
            for j in range(m):
                if land[i][j]==1:
                    if (i,j) not in visi:
                        q.append((i,j))
                        
                        

                        visi.add((i,j))
                        mx=i
                        my=j
                        while q:
                            r,c=q.popleft()
                            mx=max(mx,r)
                            my=max(my,c)
                            
                            for dr,dc in d:
                                nr=dr+r
                                nc=dc+c
                                if 0<=nr<n and 0<=nc<m:
                                    if land[nr][nc]==0:
                                        continue
                                    if (nr,nc) not in visi:
                                        q.append((nr,nc))
                                        
                                        visi.add((nr,nc))

                        ans.append([i,j,mx,my])

        return ans

                    

                    
