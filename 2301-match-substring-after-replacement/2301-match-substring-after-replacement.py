class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        d=defaultdict(set)
        for i,j in mappings:
            d[i].add(j)
        n=len(s)
        ns=len(sub)
        print(d)
        for i in range(n-ns+1):
            v=True
            for j in range(ns):
                if s[i+j]==sub[j]:
                    continue
                if s[i+j] not in d[sub[j]]:
                    
                    v= False
                    break

            if v:
                return True
        return False