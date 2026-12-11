class TrieNode:
    def __init__(self):
        self.children = {}

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def add(self, board, i, j):


        def dfs(i, j, node, visited):
            if i + 1 < len(board) and (i+1, j) not in visited:
                if board[i+1][j] not in node.children:
                    node.children[board[i+1][j]] = TrieNode() 
                visited.add((i+1, j))
                dfs(i + 1, j, node.children[board[i+1][j]], visited)
                visited.remove((i+1, j))


            if i - 1 >= 0  and (i-1, j) not in visited:
                if board[i-1][j] not in node.children:
                    node.children[board[i-1][j]] = TrieNode()
                visited.add((i - 1, j))
                dfs(i - 1, j, node.children[board[i-1][j]], visited)
                visited.remove((i - 1, j))


            if j + 1 < len(board[i]) and (i, j + 1) not in visited:
                if board[i][j+1] not in node.children:
                    node.children[board[i][j+1]] = TrieNode()
                
                visited.add((i, j + 1,))
                dfs( i, j + 1, node.children[board[i][j+1]], visited)
                visited.remove((i, j + 1,))

            if j - 1 >= 0 and (i, j - 1) not in visited:
                if board[i][j-1] not in node.children:
                    node.children[board[i][j-1]] = TrieNode()
                visited.add((i, j - 1,))
                dfs( i, j - 1, node.children[board[i][j-1]], visited)
                visited.remove((i, j - 1,))
        visited = set()
        visited.add((i, j))
        dfs(i, j, self.root, visited)
    
    
    def search(self, word):
        node = self.root
        for i in range(1, len(word)):
            if word[i] not in node.children:
                return False
            node = node.children[word[i]]
        return True


        

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        table = [None] * 26


        for i in range(len(board)):
            for j in range(len(board[i])):
                if not table[ord(board[i][j]) - 97]:
                    table[ord(board[i][j]) - 97] = Trie()
                table[ord(board[i][j]) - 97].add(board, i, j)
        
        results = []
        # print(table[0].root.children)
        for word in words:
            if not table[ord(word[0]) - 97]:
                continue
            if table[ord(word[0]) - 97].search(word):
                results.append(word)
        return results




