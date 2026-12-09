class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        sub = []

        def dfs(nums, target, sub, res, i):
            if target == 0 and sub not in res:
                res.append(list(sub))
                return
            
            if target < 0 or i >= len(nums):
                return

            sub.append(nums[i])

            dfs(nums, target - nums[i], sub, res, i+1)

            sub.pop()

            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            dfs(nums, target, sub, res, i+1)

        dfs(candidates, target, sub, res, 0)

        return res
        