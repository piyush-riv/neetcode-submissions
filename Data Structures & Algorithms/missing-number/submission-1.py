class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        mx=(n * (n + 1) // 2) 
        return mx- sum(nums)