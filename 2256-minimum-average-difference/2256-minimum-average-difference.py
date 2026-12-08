class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        p = [0] * (n + 1)
        for i in range(len(nums)):
            p[i + 1] = p[i] + nums[i]
        mi = float("inf")
        v = 0
        for i in range(1,len(p)):
            s = p[i] // i
            k = p[-1] - p[i] 
            g = (len(p) - i)-1
            if g == 0:
                if abs(s - k) < mi:
                    mi = abs(s - k)
                    v = i - 1
            else:
                if abs(s - (k // g)) < mi:
                    mi = abs(s - (k // g))
                    v = i - 1
        return v


        