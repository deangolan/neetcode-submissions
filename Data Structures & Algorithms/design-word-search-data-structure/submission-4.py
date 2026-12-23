class Node:
    def __init__(self):
        self.children = {}
        self.isWord = False

class WordDictionary:
    def __init__(self):
        self.root = Node()

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, Node())
        node.isWord = True

    def search(self, word: str) -> bool:
        N = len(word)
        def dfs(node: Node, i: int) -> bool:
            if i >= N:
                return node.isWord
            ch = word[i]
            if ch == '.':
                return any(dfs(n, i+1) for n in node.children.values())
            elif ch in node.children:
                return dfs(node.children[ch], i+1)
            return False
        return dfs(self.root, 0)