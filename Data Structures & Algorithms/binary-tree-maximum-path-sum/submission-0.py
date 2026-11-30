# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maxPath = float('-inf')
        def maxSum(root: Optional[TreeNode]) -> int:
            if not root:
                return 0

            maxPathLeft = maxSum(root.left)
            maxPathRight = maxSum(root.right)

            nonlocal maxPath
            tmp = root.val
            if maxPathLeft > 0:
                tmp += maxPathLeft
            if maxPathRight > 0:
                tmp += maxPathRight

            maxPath = max(tmp, maxPath)

            return max(root.val+maxPathLeft, root.val+maxPathRight, root.val)

        maxSum(root)
        return maxPath