class TrieNode:

    def __init__(self):
        self.children = {}
        self.endOfWord = False

class PrefixTree:

    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        curr = self.root
        for token in word:
            if token not in curr.children:
                curr.children[token] = TrieNode()
            curr = curr.children[token]
        curr.endOfWord = True

    def search(self, word: str) -> bool:
        curr = self.root
        for token in word:
            if token not in curr.children:
                return False
            curr = curr.children[token]
        
        return curr.endOfWord
        

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for token in prefix:
            if token not in curr.children:
                return False
            curr = curr.children[token]
        
        return True
        