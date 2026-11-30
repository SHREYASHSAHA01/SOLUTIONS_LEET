class Solution(object):
    def countAndSay(self, n):
        """
        :type n: int
        :rtype: str
        """
        s = "1"
        for _ in range(n-1):
            lis = []
            new = s[0]
            i = 0
            count = 0
            for char in s:
                if new != char:
                    lis.append(str(count)+new)
                    new = char
                    count = 0
                count += 1
            lis.append(str(count)+ new)
            s = "".join(lis)
        return s


        