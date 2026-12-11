class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            return False
        n = len(s)
        i = 0
        j = 0
        for c in t:
            o_i = i
            o_j = j
            if o_i < n and s[o_i] == c:
                i = o_i + 1
            j = o_j
            if o_j < n and s[o_j] == c:
                j = max(j,o_j + 1)
            if o_i < n:
                j = max(j,o_i + 1)
            if j == n:
                return True
        return False

        