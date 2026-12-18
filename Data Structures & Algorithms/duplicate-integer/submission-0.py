class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dict = {}
        n = len(nums)
        for num in nums:
            if num in dict:
                return True
        
            dict[num] = 1
        return False