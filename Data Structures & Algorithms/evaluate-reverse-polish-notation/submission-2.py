class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s = []

        for i in range(len(tokens)):
            j = tokens[i]

            if (j=="+"):
                o1 = s.pop()
                o2 = s.pop()

                s.append(o1+o2)
            elif(j=="-"):
                o1 = s.pop()
                o2 = s.pop()

                s.append(o2-o1)
            elif(j=="*"):
                o1 = s.pop()
                o2 = s.pop()

                s.append(o1*o2)
            elif(j=="/"):
                o1 = s.pop()
                o2 = s.pop()

                s.append(int(o2/o1))
            else:
                s.append(int(j))

        return s.pop()