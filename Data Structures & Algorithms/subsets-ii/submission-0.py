class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = [[]]

        def backtrack(curList, idx):
            res.append(curList.copy())
            if len(curList) == len(nums):
                return

            for i in range(idx, len(nums)):
                if i > idx and nums[i] == nums[i - 1]:
                    continue
                curList.append(nums[i])
                backtrack(curList, i + 1)
                curList.pop()

        nums.sort()

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            cur = [nums[i]]
            backtrack(cur, i + 1)

        return res