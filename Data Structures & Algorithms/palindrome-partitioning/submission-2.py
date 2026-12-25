class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []

        def backtrack(cur, start, end): 
            print(s[start:end])
            if end == len(s) and s[start:end] == s[start:end][::-1]:
                res.append(cur + [s[start:end]])
                return
            elif end == len(s) and not s[start:end] == s[start:end][::-1]:
                return

            # skip partitioning
            backtrack(cur, start, end + 1)

            # partition if the current string is a palindrome
            if s[start:end] == s[start:end][::-1]:
                backtrack(cur + [s[start:end]], end, end + 1)

        backtrack([], 0, 1)

        return res
            
