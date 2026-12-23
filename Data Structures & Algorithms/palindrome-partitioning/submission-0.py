class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        def dfs(idx, s, cur, res):
            if idx == len(s):
                res.append(cur[:])
                return

            temp = ""

            for i in range(idx, len(s)):
                temp += s[i]

                if temp == temp[::-1]:
                    cur.append(temp)
                    dfs(i+1, s, cur, res)

                    cur.pop()
        
        dfs(0, s, [], res)

        return res