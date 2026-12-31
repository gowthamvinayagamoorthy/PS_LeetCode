class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        g=[[] for _ in range(len(edges)+1)]
        for i,j in edges:
            g[i-1].append(j-1)
            g[j-1].append(i-1)
        for i,v in enumerate(g):
            if len(v)==len(edges):
                return i+1



        