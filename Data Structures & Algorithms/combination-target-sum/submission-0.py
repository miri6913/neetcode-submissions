class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        sub = []
        res = []

        def dfs(nums, target, sub, res, i):
            if target == 0:
                res.append(list(sub))
                return
            
            if target < 0 or i >= len(nums):
                return

            sub.append(nums[i])

            dfs(nums, target - nums[i], sub, res, i)

            sub.pop()
            dfs(nums, target, sub, res, i+1)

        
        dfs(nums, target, sub, res, 0)

        return res
        