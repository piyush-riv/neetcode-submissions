class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq={}
        res=[]
        for i in range (len(nums)):
            if nums[i] in freq.keys():
                freq[nums[i]]+=1
            else:
                freq[nums[i]]=1
        cutoff= sorted(freq.values(),reverse=True)[k-1]

        for i,j in freq.items():
            if j>=cutoff:
                res.append(i)
        return res