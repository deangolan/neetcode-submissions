class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        subset = []

        def dfs(i):
            if i == len(nums):
                res.append(subset.copy())
                return
            # Take current number
            subset.append(nums[i])
            i += 1
            dfs(i)
            # Don't take
            subset.pop()
            while i < len(nums) and nums[i-1] == nums[i]:
                i += 1
            dfs(i)

        dfs(0)
        return res