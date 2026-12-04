class Solution(object):
    def multiply(self, num1, num2):
        """
        :type num1: str
        :type num2: str
        :rtype: str
        """
        if num1 == "0" or num2 == "0":
            return "0"

        res = [ 0 ] * (len(num1) + len(num2))

        for i in range(len(num1) - 1, -1, -1):
            for j in range(len(num2) - 1, -1, -1):
                mul = (ord(num1[i]) - ord('0')) * (ord(num2[j]) - ord('0'))
                
                p1 = i + j     
                p2 = i + j + 1  
                
                total = mul + res[p2]
                
                res[p2] = total % 10
                res[p1] += total // 10

        result_str = "".join(map(str, res)).lstrip("0")
        
        return result_str if result_str else "0"
            
        