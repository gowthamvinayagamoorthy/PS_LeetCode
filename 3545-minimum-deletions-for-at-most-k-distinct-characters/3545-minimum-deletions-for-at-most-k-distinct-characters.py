class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        if len(freq) <= k:
            return 0
        freq = sorted(freq.items(), key = operator.itemgetter(1))
        ans = 0
        count = len(freq) - k
        for i in freq:
            ans += i[1]
            count -= 1
            if count == 0:
                return ans