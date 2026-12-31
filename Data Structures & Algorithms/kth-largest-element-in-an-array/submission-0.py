class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        num_arr = [-1 * num for num in nums]

        heapq.heapify(num_arr)
        ret = 0
        for _ in range(k):
            ret = heapq.heappop(num_arr)
        
        return -1 * ret
        