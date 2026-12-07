class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        sub = []

        def dfs(i, arr, res, sub):
            if i == len(arr):
                res.append(list(sub))
                return

            sub.append(arr[i])
            dfs(i+1, arr, res, sub)

            sub.pop()
            dfs(i+1, arr, res, sub)

        dfs(0, nums, res, sub)
        
        return res