class Solution:
    def isValid(self, s: str) -> bool:
        st = list()
        valid = "[({"
        for i in s:
            if i in valid:
                st.append(i)
            else:
                if len(st) == 0:
                    return False
                if (i == ")" and st[-1] != "(") or (i == "]" and st[-1] != "[") or (i == "}" and st[-1] != "{"):
                    return False
                else:
                    st.pop()
        
        return len(st) == 0