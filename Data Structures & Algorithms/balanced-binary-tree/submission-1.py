# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.ret = True
        def dfs(node):
            if not node:
                return 0, True
            
            left_node_val, left_val = dfs(node.left)
            right_node_val, right_val = dfs(node.right)

            if abs(right_node_val - left_node_val) > 1:
                self.ret = False
                return max(right_node_val, left_node_val) + 1, False
            else:
                return max(right_node_val, left_node_val) + 1, True
        
        val, ret = dfs(root)
        return self.ret and ret