class Solution:
    def isPalindrome(self, x: int) -> bool:
        a=[]
        y=str(x)
        for i in y:
            a.append(i)
        b= a[::-1]
        if (a==b):
            return True
        else:
            return False
            


