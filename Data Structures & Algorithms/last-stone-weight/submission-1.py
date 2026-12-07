class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones=[-s for s in stones]
        heapq.heapify(stones)
        minHeap=stones
       
        while len(minHeap)>1:
            x=-heapq.heappop(minHeap)
            y=-heapq.heappop(minHeap)
            
            if x!=y:
                heapq.heappush(minHeap, y-x)

        return -minHeap[0] if minHeap else 0
        