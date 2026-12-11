class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        sub = []
        res = []

        def dfs(nums, sub, res, i):
            if i == len(nums):
                res.append(list(sub))
                return

            sub.append(nums[i])
            dfs(nums, sub, res, i+1)

            sub.pop()

            while i+1 < len(nums) and nums[i] == nums[i+1]:
                i += 1
            dfs(nums, sub, res, i+1)

        nums.sort()
        dfs(nums, sub, res, 0)

        return res
        