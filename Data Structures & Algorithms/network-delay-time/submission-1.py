from collections import defaultdict, deque
import heapq
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj_map = defaultdict(list)
        for u, v, t in times:
            adj_map[u].append((v, t))
        
        heap = []
        heap.append((0, k))
        heapq.heapify(heap)

        ans = [-1]* (n+1)

        while heap:
            curr_t, curr_n = heapq.heappop(heap)
            for neigh, t in adj_map[curr_n]:
                if ans[neigh] == -1 or t + curr_t < ans[neigh]:
                    ans[neigh] = t+curr_t
                    heapq.heappush(heap, (t+curr_t, neigh))
        
        res = float('-inf')
        print(ans)
        for i in range(1, n+1):
            if i != k:
                if ans[i] == -1:
                    return -1
                res = max(ans[i], res)
        return res

        