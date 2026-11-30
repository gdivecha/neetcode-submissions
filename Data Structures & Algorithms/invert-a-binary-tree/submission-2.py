# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # Expectation:
        # - Requirements:
        #   - Given a root of a binary tree
        #   - Invert the binary tree and return its root
        # - Constraints:
        #   - 0 <= The number of nodes in the tree <= 100.
        #   - -100 <= Node.val <= 100
        
        # Pseudocode:
        # - @ 1:
        #   - Is 1.left Null? No:
        #     - @ 2:
        #       - Is 2.left Null? No:
        #         - @ 4:
        #           - Is 4.left Null? Yes
        #           - Is 4.right Null? Yes
        #           - Return 4
        #       - Is 2.right Null? No:
        #         - @ 5:
        #           - Is 5.left Null? Yes
        #           - Is 5.right Null? Yes
        #           - Return 5
        #       - Switch left and right
        #     - Return 2
        #   - Is 1.right Null? No:
        #     - @ 3:
        #       - Is 3.left Null? No:
        #         - @ 6:
        #           - Is 6.left Null? Yes
        #           - Is 6.right Null? Yes
        #           - Return 6
        #       - Is 3.right Null? No:
        #         - @ 7:
        #           - Is 7.left Null? Yes
        #           - Is 7.right Null? Yes
        #           - Return 7
        #       - Switch left and right
        #     - Return 3
        #   - Switch left and right
        #   - Return 1

        if root is None:
            return None
        leftNode = self.invertTree(root.left)
        rightNode = self.invertTree(root.right)
        root.left = rightNode
        root.right = leftNode
        return root

        
