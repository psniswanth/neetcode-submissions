import heapq
import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        
        def make_item(l):
            x = l[0]
            y = l[1]

            dist = math.sqrt(x**2+y**2)

            return (dist,l)

        heap = []

        for i in points:
            heapq.heappush(heap,make_item(i))

        result = []
        for i in range(k):
            elem = heapq.heappop(heap)
            result.append(elem[1])

        return result