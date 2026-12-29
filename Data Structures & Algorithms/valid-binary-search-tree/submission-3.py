# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # Expectations:
        # - Requirments:
        #   - Given a root of a binary tree, return true if it is a valid
        #     binary search tree, false otherwise
        # - Extended Logic:
        #   - A valid binary seearch tree meets 3 conditions:
        #     - Each node's left subtree contains nodes with keys < node's key
        #     - Each node's right subtree contains nodes with keys > node's key
        #     - Both the left and right subtrees are also binary search trees.
        # - Constraints:
        #   - 1 <= The number of nodes in the tree <= 10000.
        #   - -1000000000 <= Node.val <= 1000000000
        
        # Approach:
        # - I could just traverse through each node in the inorder traversal format
        #   and lay down in an array form each node's key from left to right, then
        #   traverse through this newly created array from left to right, and if
        #   the array does not follow strict ascending order, then return false
        #   - This would be on time complexity O(n) and space O(n)
        #   - Seems a little too simple
        # - I'm not sure if were talking about a proper BST (every node has either 0
        #   or 2 children, while perfect BST is one where all leaves sit at the
        #   same depth), but may be something to keep in mind
        #   - My approach could be that per node, I check whether the left node's
        #     key is smaller than current node's key and vice verse with right node
        #     and if that is the case, then we recall this function on the left node
        #     and then same with the right
        #   - The issue would become the fact that I have to return true at the end
        #     which the recursive call would not be able to return so maybe I could
        #     also do this iteratively

        # Pseudocode:
        # - Create a stack called stack and put the root in it -> stack = [root]
        # - while stack is not empty:
        #   - current = pop stack and check the children:
        #     - Assuming the BST can be of any type:
        #     - If the left child is not Null:
        #       - If not (left.val < current.val) -> Return False
        #     - If the right child is not Null:
        #       - If not (right.val > current.val) -> Return False
        #     - stack.append(right) then stack.append(left)
        # - Return True in the end

        # stack = [root]
        # while stack:
        #     current = stack.pop()
        #     if current.right:
        #         if not (current.right.val > current.val):
        #             return False
        #         else:
        #             stack.append(current.right)
        #     if current.left:
        #         if not (current.left.val < current.val):
        #             return False
        #         else:
        #             stack.append(current.left)
        # return True

        stack = [(root, None, None)]
        while stack:
            current, low, high = stack.pop()
            if low is not None and current.val <= low:
                return False
            if high is not None and current.val >= high:
                return False
            if current.right:
                stack.append((current.right, current.val, high))
            if current.left:
                stack.append((current.left, low, current.val))
        return True

