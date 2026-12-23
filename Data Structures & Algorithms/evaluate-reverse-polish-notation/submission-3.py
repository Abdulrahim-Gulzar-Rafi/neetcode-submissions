class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        st = []
        for i in tokens:
            if i[-1].isdigit():
                st.append(int(i))
            else:
                a = st.pop()
                b = st.pop()
                if i == "+":
                    c = a + b
                    st.append(c)
                elif i == "-":
                    c = b - a
                    st.append(c)
                elif i == "*":
                    c = a * b
                    st.append(c)
                else:
                    c = int(b / a)
                    st.append(c)

        return st[-1]
