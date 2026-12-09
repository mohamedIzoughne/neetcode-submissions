class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        
        def rev(rest):

            if len(rest) == 0:
                return True

            for word in wordDict:
                if rest.startswith(word):
                    if rev(rest[len(word):]):
                        return True
            
            return False
        
        return rev(s)
            
