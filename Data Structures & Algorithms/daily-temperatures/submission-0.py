class Solution:
    def dailyTemperatures(self, temp: List[int]) -> List[int]:
        n = len(temp)
        nge = [0] * n
        st = []

        for i in range(n - 1, -1, -1):
            curr = i
            while st and temp[st[-1]] <= temp[curr]:
                st.pop()
            if st:
                nge_i = st[-1]
                nge[i] = nge_i - curr
            st.append(curr)

        return nge
