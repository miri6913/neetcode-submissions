class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        stack = []
        result = []

        def backtracking(openN, closeN, n):
            if openN == closeN == n:
                result.append("".join(stack))
                return
            
            if openN < n:
                stack.append("(")
                backtracking(openN+1, closeN, n)
                stack.pop()
            if closeN < openN:
                stack.append(")")
                backtracking(openN, closeN+1, n)
                stack.pop()
        
        backtracking(0, 0, n)

        return result
        