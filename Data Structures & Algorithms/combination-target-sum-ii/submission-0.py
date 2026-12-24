class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        subset = []
        s = 0
        def dfs(i):
            nonlocal s
            if s == target:
                res.append(subset.copy())
                return
            if i == len(candidates) or s > target:
                return
            subset.append(candidates[i])
            s += candidates[i]
            dfs(i+1)
            s -= subset.pop()
            n = candidates[i]
            while i < len(candidates) and candidates[i] == n:
                i += 1
            dfs(i)

        dfs(0)
        return res
            