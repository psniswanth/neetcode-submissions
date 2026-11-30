import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)

        heap = stones
    
        while (len(heap)>=2):
            x = heapq.heappop_max(heap)
            y = heapq.heappop_max(heap)

            diff = x - y

            if diff==0:
                continue
            else:
                heapq.heappush_max(heap,diff)

        if not heap:
            return 0
        else:
            return heap[0]