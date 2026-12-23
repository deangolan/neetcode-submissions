class WordDictionary:

    def __init__(self):
        self.root = {}

    def addWord(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node['#'] = None

    def search(self, word: str) -> bool:
        def dfs(node, rest):
            if not node:
                return False
            if rest == '':
                return '#' in node
            ch = rest[0]
            if ch == '.':
                return any(dfs(n, rest[1:]) for n in node.values())
            if ch not in node:
                return False
            return dfs(node[ch], rest[1:])
        return dfs(self.root, word)
