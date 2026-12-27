class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if(len(s)<len(t)):
            return ""

        t_ht = {}
        for c in t:
            if(c in t_ht):
                t_ht[c]+=1
            else:
                t_ht[c]=1

        lb = 0
        ub = len(s)

        s_ht = {}
        for i in range(len(s)):
            if(s[i] in t_ht):
                if(s[i] in s_ht):
                    s_ht[s[i]].append(i)

                    if(len(s_ht[s[i]])>t_ht[s[i]]):
                        s_ht[s[i]].popleft()
                else:
                    s_ht[s[i]] = deque([i])

                # Check if all required characters are present
                if all(c in s_ht and len(s_ht[c]) == t_ht[c] for c in t_ht):

                    # Find the earliest required character
                    left = min(indices[0] for indices in s_ht.values())
                    right = i

                    # Update the shortest window
                    if(right-left < ub-lb):
                        lb = left
                        ub = right

        if(ub == len(s)):
            return ""

        return s[lb:ub+1]

        





        

        