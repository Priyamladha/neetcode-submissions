class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxHeap = []

        for point in points:
            x,y = point
            dist = math.sqrt(x**2 + y**2)
            heapq.heappush_max(maxHeap, (dist, x , y))

            if len(maxHeap) > k:
                heapq.heappop_max(maxHeap)

        ans = [[x, y] for _, x, y in maxHeap]

        return ans