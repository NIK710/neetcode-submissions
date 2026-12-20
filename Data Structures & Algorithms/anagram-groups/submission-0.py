class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output = []
        words = {}

        j = 0
        for i in strs:
            new_str= "".join(sorted(i))

            if new_str in words:
                idx = words[new_str]
                output[idx].append(i)
            else:
                words[new_str] = j
                output.append([i])
                j+=1
        
        return output