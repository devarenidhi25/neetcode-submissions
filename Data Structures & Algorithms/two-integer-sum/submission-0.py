class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        seen = {}
        for i in range(n):
            num = nums[i]
            need = target - num
            if need in seen:
                return [seen[need], i]
            seen[num] = i