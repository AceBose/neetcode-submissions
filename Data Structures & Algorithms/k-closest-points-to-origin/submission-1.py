import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for point in points:
            dist = (point[0] * point[0]) + (point[1] * point[1])
            tup = (dist, point)
            heap.append(tup)
        

        heapq.heapify(heap)
        res = []
        for _ in range(k):
            tup = heapq.heappop(heap)
            res.append(tup[1])
        
        return res
            
        