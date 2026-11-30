# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # Expectations:
        # - Requirements:
        #   - Given a root node of a binary tree
        #   - Return max depth:
        #     - Depth = number of nodes along the longest path 
        #               from the root node down to the farthest leaf node
        # - Constraints:
        #   - 0 <= The number of nodes in the tree <= 100
        #   - -100 <= Node.val <= 100
        
        # Trace of Behavior:
        # - e.g #1:
        #   - @ 1:
        #     - Is 1 Null? NO:
        #       - Left of 1 = @ 2:
        #         - Is 2 Null? NO:
        #           - Left of 2 = @ Null:
        #             - Is Null Null? YES:
        #               - Return 0
        #           - Right of 2 = @ Null:
        #             - Is Null Null? YES:
        #               - Return 0
        #           - Return 1 + max(left depth, rigth depth) = 1 + max(0,0) = 1 + 0 = 1
        #       - Right of 1 = @ 3:
        #         - Is 3 Null? NO:
        #           - Left of 3 = @ 4:
        #             - Is 4 Null? NO:
        #               - Left of 4 = @ Null:
        #                 - Is Null Null? YES:
        #                   - Return 0
        #               - Right of 4 = @ Null:
        #                 - Is Null Null? YES:
        #                   - Return 0
        #               - Return 1 + max(left depth, rigth depth) = 1 + max(0,0) = 1 + 0 = 1
        #           - Right of 3 = @ Null:
        #             - Is Null Null? YES:
        #               - Return 0
        #           - Return 1 + max(left depth, rigth depth) = 1 + max(1,0) = 1 + 1 = 2
        #       - Return 1 + max(left depth, rigth depth) = 1 + max(1,2) = 1 + 2 = 3

        if root is None:
            return 0
        maxLeftDepth = self.maxDepth(root.left)
        maxRightDepth = self.maxDepth(root.right)
        return (1 + max(maxLeftDepth,maxRightDepth))
        
