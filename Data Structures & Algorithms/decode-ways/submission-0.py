class Solution:
    def numDecodings(self, s: str) -> int:
        
        def traverse(i):
            if i >= len(s):
                return 1
            if s[i] == '0':
                return 0
            
            result = 0
            if i  < len(s) and s[i] != '0':
                result += traverse(i +1)
            
            if i+1 < len(s) and int(s[i:i+2]) <= 26:
                result += traverse(i + 2)


            return result
        return traverse(0)



# 11027 -> i = 0, j = 1    
