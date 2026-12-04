class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []
        for point in points:
            dist = -1* (point[0]*point[0] + point[1]* point[1])
            heapq.heappush(heap, (dist, point))
            if len(heap) > k:
                heapq.heappop(heap)
        
        return [point for dist, point in heap]