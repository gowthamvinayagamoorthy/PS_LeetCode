class Solution:
    def minimumBuckets(self, ham: str) -> int:
        l=list(ham)
        c=0
        for i in range(len(l)):
            if l[i]=="H":
                if i>0 and l[i-1]=="B":
                    continue
                elif i<len(l)-1 and l[i+1]==".":
                    l[i+1]="B"
                    c+=1
                elif i>0 and l[i-1]==".":
                    c+=1
                else:
                    return -1
        return c
