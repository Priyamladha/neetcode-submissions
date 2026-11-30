# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        out = []

        def preOrder(root):
            if not root:
                out.append(",#")
                return
            out.append(f",{root.val}")
            preOrder(root.left)
            preOrder(root.right)
        
        preOrder(root)
        return "".join(out)

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        nodeList = data.split(",")[1:]
        index = 0

        def dfs():
            nonlocal index
            if nodeList[index] == "#":
                index += 1
                return None
            
            node = TreeNode(nodeList[index])
            index +=1
            node.left = dfs()
            node.right = dfs()

            return node

        return dfs()

    

        