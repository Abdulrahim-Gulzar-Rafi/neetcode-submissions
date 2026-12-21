class Solution:
    def calPoints(self, operations: List[str]) -> int:
        st = list()
        for i in operations:
            if i == "+":
                a = st[-1]
                b = st[-2]
                st.append(int(a) + int(b))
            elif i == "D":
                a = st[-1]
                st.append(2 * int(a))
            elif i == "C":
                st.pop()
            else:
                st.append(int(i))
        s = 0
        for i in st:
            s += i
        return s