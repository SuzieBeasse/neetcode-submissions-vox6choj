import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.heap = []
        self.k = k
        i = 0
        while len(self.heap) < k and i < len(nums):
            heapq.heappush(self.heap, nums[i])
            i += 1
        while i < len(nums):
            heapq.heappushpop(self.heap, nums[i])
            i += 1

        

    def add(self, val: int) -> int:
        if not self.heap or len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        elif val > self.heap[0]:
            heapq.heappushpop(self.heap, val)
        return self.heap[0]
        
# Design 
# Use a min heap that is K element long and return the first element when you add to the stream 