class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []

        for point in points:
            x,y = point
            dist = (x**2 + y**2)
            minHeap.append((dist, x , y))

        ans = []
        heapq.heapify(minHeap)
        
        while k:
            _, x, y = heapq.heappop(minHeap)
            ans.append([x,y])
            k -= 1

        return ans