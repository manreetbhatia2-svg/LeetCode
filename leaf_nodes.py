

# 872. Leaf-Similar Trees 
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def leafSimilar(self, root1: TreeNode | None, root2: TreeNode | None) -> bool:
        leaf1 = []
        leaf2 = []
        def dfs (root, leaf):
            if root is None:
                return
            if (root.left is None and root.right is None):
                leaf.append(root.val)
                return
            dfs(root.left, leaf)
            dfs(root.right, leaf)
            
        dfs(root1, leaf1)
        dfs(root2, leaf2)
        print(leaf1)
        print(leaf2)
        return leaf1 == leaf2