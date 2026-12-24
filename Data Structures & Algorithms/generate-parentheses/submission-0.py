class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def backtrack(curStr, leftCt, rightCt):
            if len(curStr) == 2*n:
                res.append(curStr)
                return

            if leftCt < n:
                # curStr += "("
                backtrack(curStr + "(", leftCt + 1, rightCt)
                # curStr -= "("

            if rightCt < n and leftCt > rightCt:
                # curStr += ")"
                backtrack(curStr + ")", leftCt, rightCt + 1)

        backtrack("", 0, 0)
        return res