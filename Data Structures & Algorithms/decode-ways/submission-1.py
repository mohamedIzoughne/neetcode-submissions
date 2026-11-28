class Solution:
    def numDecodings(self, s: str) -> int:
        
        def traverse(i, memo):
            if i >= len(s):
                return 1
            if s[i] == '0':
                return 0
            if i in memo:
                return memo[i]

            result = 0
            if i  < len(s) and s[i] != '0':
                result += traverse(i +1, memo)
            
            if i+1 < len(s) and int(s[i:i+2]) <= 26:
                result += traverse(i + 2, memo)
            
            memo[i] = result 

            return result 
        return traverse(0, {})



# 11027 -> i = 0, j = 1    
