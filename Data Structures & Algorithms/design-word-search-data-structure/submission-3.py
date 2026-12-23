class WordDictionary:

    def __init__(self):
        self.root = {}

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node['#'] = None

    def search(self, word: str) -> bool:
        N = len(word)
        def dfs(node, i):
            if not node:
                return False
            if i == N:
                return '#' in node
            ch = word[i]
            if ch == '.':
                return any(dfs(n, i+1) for n in node.values())
            if ch not in node:
                return False
            return dfs(node[ch], i+1)
        return dfs(self.root, 0)
