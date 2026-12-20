class Solution(object):
    def subArrayRanges(self, nums):

        def calc(a):
            n = len(a)
            st = []
            l = [-1] * n
            r = [n] * n

            for i in range(n):
                while st and a[st[-1]] <= a[i]:
                    st.pop()

                if st:
                    l[i] = st[-1]

                st.append(i)

            st = []

            for i in range(n - 1, -1, -1):
                while st and a[st[-1]] < a[i]:
                    st.pop()

                if st:
                    r[i] = st[-1]

                st.append(i)

            ans = 0

            for i in range(n):
                ans += a[i] * (i - l[i]) * (r[i] - i)

            return ans

        return calc(nums) + calc([-x for x in nums])