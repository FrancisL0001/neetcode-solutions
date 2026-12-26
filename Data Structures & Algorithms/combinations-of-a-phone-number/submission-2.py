class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if digits == "":
            return []
        mp = {
            "2" : ["a", "b", "c"],
            "3" : ["d", "e", "f"],
            "4" : ["g", "h", "i"],
            "5" : ["j", "k", "l"],
            "6" : ["m", "n", "o"],
            "7" : ["p", "q", "r", "s"],
            "8" : ["t", "u", "v"],
            "9" : ["w", "x", "y", "z"] 
        }

        res = []
        n = len(digits)

        def backtrack(curStr):
            k = len(curStr)
            if k == n:
                res.append(curStr)
                return

            for c in mp[digits[k]]:
                backtrack(curStr + c)

        backtrack("")

        return res