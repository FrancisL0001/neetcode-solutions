class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def backtrack(curList, curSum, idx):
            nonlocal res
            if curSum == target: 
                res.append(curList.copy())
                return 

            if curSum > target:
                return

            for i in range(idx, len(nums)):
                curList.append(nums[i]) 
                backtrack(curList, curSum + nums[i], i)
                curList.pop()

        for i in range(len(nums)):
            cur = [nums[i]]
            backtrack(cur, nums[i], i)

        return res