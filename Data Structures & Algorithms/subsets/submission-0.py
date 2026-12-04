class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res=[]
        sub=[]

        def f(i):
            if i>=len(nums):
                res.append(sub.copy())
                return 
            sub.append(nums[i])
            f(i+1)
            sub.pop()
            f(i+1)
        f(0)
        return res