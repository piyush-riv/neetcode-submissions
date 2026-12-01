class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        for i in nums:
            idx=abs(i)-1
            if nums[idx]<0:
                return abs(i)
            nums[idx]*=-1
        return -1
#Negative marking (also called in-place index hashing) uses the array's own indices as a makeshift hash set by flipping the sign of elements to record which numbers have already been seen.