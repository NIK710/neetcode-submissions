class Solution:
    def isPalindrome(self, s: str) -> bool:
        str2 = ""

        for c in s:
            if c.isalnum():
                str2 += c.lower()

        j = len(str2) - 1

        for i in range(len(str2) // 2):
            if str2[i] != str2[j]:
                return False

            j -= 1

        return True