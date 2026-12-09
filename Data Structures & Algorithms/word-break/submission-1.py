class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        def rev(rest, memo):

            if len(rest) == 0:
                return True
            if rest in memo:
                return memo[rest]

            for word in wordDict:
                if rest.startswith(word):
                    if rev(rest[len(word):], memo):
                        return True
            
            memo[rest] = False
            return False
        
        return rev(s, {})
            
