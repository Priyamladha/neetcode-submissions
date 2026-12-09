class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        res = []
        visited = set()
        def dfs(curr, nums):
            if len(curr) == len(nums):
                res.append(curr.copy())
                return

            for i in range(len(nums)):
                if nums[i] in visited:
                    continue

                visited.add(nums[i])
                curr.append(nums[i])
                dfs(curr, nums)

                visited.remove(nums[i])
                curr.pop()

        dfs([], nums)
        return res
                

    

        