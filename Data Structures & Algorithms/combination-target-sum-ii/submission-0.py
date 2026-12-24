class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []

        def backtrack(curList, curSum, idx):
            if curSum == target:
                res.append(curList.copy())
                return

            if curSum > target:
                return

            for i in range(idx + 1, len(candidates)):
                if i - 1 > idx and candidates[i - 1] == candidates[i]:
                    continue
                curList.append(candidates[i])
                backtrack(curList, curSum + candidates[i], i)
                curList.pop()

        # candidates = list(set(candidates))
        candidates.sort()

        for i in range(len(candidates)):
            if i > 0 and candidates[i] == candidates[i - 1]:
                continue
            cur = [candidates[i]]
            backtrack(cur, candidates[i], i)

        return res