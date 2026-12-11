
class Node:
    def __init__(self):
        self.children = {}
        self.is_end = False

class WordDictionary:

    def __init__(self):
        self.root = Node()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = Node()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        def dfs(i, node):
            if i == len(word) - 1:
                if word[i] in node.children and node.children[word[i]].is_end:
                    return True
                if word[i] == '.':
                    for child in node.children.values():
                        if child.is_end:
                            return True
                return False


            if word[i] in node.children:
                return dfs(i + 1, node.children[word[i]])
            
            if word[i] == ".":
                for child in node.children.values():
                    if dfs(i + 1, child):
                        return True
            return False

        return dfs(0, self.root)
