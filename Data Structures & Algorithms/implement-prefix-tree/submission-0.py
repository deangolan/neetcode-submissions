class PrefixTree:

    def __init__(self):
        self.trie = {}
        self.words = set()

    def insert(self, word: str) -> None:
        self.words.add(word)
        layer = self.trie
        for ch in word:
            layer.setdefault(ch, {})
            layer = layer[ch]

    def search(self, word: str) -> bool:
        return word in self.words

    def startsWith(self, prefix: str) -> bool:
        layer = self.trie
        for ch in prefix:
            if not layer:
                return False
            layer = layer.get(ch, None)
        return layer is not None