class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify_max(nums)

        ans = 0
        while k:
            ans = heapq.heappop_max(nums)
            k -= 1
        
        return ans