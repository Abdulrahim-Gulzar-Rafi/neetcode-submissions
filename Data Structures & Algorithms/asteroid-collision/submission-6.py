class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        st = list()
        for i in asteroids:
            if not st:
                st.append(i)
            else:
                if i < 0:
                    while st and abs(i) > st[-1] > 0:
                        st.pop()
                    if not st or st[-1] < 0:
                        st.append(i)
                    if st[-1] == abs(i):
                        st.pop()
                else:
                    st.append(i)

        return st
