class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        st = []
        for i in range(len(asteroids)):
            if not st:
                st.append(asteroids[i])

            else:
                if asteroids[i] > 0:
                    st.append(asteroids[i])
                
                elif asteroids[i] < 0 :
                    if st[-1] < 0:
                        st.append(asteroids[i])

                    elif st[-1] + asteroids[i] == 0:
                        st.pop()
                    else:
                        while(st[-1] > 0 and abs(asteroids[i]) > st[-1]):
                            st.pop()
                            if len(st) == 0 :
                                st.append(asteroids[i])
                                break
                            if st[-1] < 0:
                                st.append(asteroids[i])
                                break
                            elif st[-1] + asteroids[i] == 0:
                                st.pop()
                                break
                        

        return st
                