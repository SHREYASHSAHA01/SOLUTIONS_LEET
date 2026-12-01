class Solution(object):
    def myAtoi(self, s):
        """
        :type s: str
        :rtype: int
        """
        INT_MIN = -2**31     
        INT_MAX = 2**31 - 1 
        lis = []
        neg = False
        i = 0
        n = len(s)
        ans = 0
        while i < n and s[i] == ' ':
            i += 1    
        if i < n and (s[i] == '-' or s[i] == '+'):
            neg = (s[i] == '-')
            i += 1
        while i < n and '0' <= s[i] <= '9':
            r = ord(s[i]) - ord('0')
            ans = ans * 10 + r
            i += 1
        if neg :
            ans = -ans
        if ans < INT_MIN:
            return INT_MIN
        if ans > INT_MAX:
            return INT_MAX
        return ans
            


            
            
        