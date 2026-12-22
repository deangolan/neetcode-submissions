class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        wordSet = set(wordList)
        # Run bfs
        res = 1
        seen = set([beginWord])
        queue = deque([beginWord])
        while queue:
            for _ in range(len(queue)):
                word = queue.popleft()
                if word == endWord:
                    return res
                for i in range(len(word)):
                    for c in alphabet:
                        w = word[:i] + c + word[i+1:]
                        if w not in seen and w in wordSet:
                            queue.append(w)
                            seen.add(w)
            res += 1
        return 0