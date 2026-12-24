class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(curList):
            if len(curList) == len(nums):
                res.append(curList.copy())
                return

            for num in nums:
                if num in set(curList):
                    continue
                curList.append(num)
                backtrack(curList)
                curList.pop()

        for num in nums:
            cur = [num]
            backtrack(cur)

        return res