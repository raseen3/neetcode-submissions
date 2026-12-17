class Solution:
    def isPalindrome(self, s: str) -> bool:
        s2 = ''
        for i in s:
            if i.isalnum():
                s2 += i.lower()
        print(s2)
        for i in range(len(s2)//2):
            if s2[i] != s2[-i-1]:
                return False
        return True