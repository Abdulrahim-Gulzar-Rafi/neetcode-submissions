class Solution:
    def calPoints(self, operations: List[str]) -> int:
        st = list()
        for i in operations:
            if i == "+":
                a = st.pop()
                b = st.pop()
                st.append(b)
                st.append(a)
                st.append(str(int(a) + int(b)))
            elif i == "D":
                a = st.pop()
                st.append(a)
                st.append(str(2 * int(a)))
            elif i == "C":
                st.pop()
            else:
                st.append(i)
        s = 0
        for i in st:
            s += int(i)
        return s