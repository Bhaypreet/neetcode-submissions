class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        lis = ["1","2","3","4","5","6","7","8","9","0"]
        z = ["+","-","*","/"]
        st = []
        for i in range(len(tokens)):
            if not st:
                st.append(int(tokens[i]))
            else:
                if tokens[i] in z:
                    b= st.pop()
                    a = st.pop()

                    if tokens[i] == "+":
                        st.append(a+b)
                    elif tokens[i] == "-":
                        st.append(a-b)
                    elif tokens[i] == "*":
                        st.append(a*b)
                    elif tokens[i] == "/":
                        st.append(int(a/b))
                else:
                    st.append(int(tokens[i]))

        return st[-1]