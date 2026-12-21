class Solution:
    def calPoints(self, operations: List[str]) -> int:
        st = list()
        for i in operations:
            if i == "+":
                st.append(st[-1] + st[-2])
            elif i == "D":
                a = st[-1]
                st.append(2 * st[-1])
            elif i == "C":
                st.pop()
            else:
                st.append(int(i))
        return sum(st)