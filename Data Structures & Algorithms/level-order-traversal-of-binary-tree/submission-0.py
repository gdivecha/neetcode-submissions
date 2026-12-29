# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # Expectations:
        # - Requirements:
        #   - Given a binary tree root, return the level order traversal
        #     of it as a nested list, where each sublist contains
        #     the values of nodes at a particular level in the tree, 
        #     from left to right
        # - Constraints:
        #   - 0 <= The number of nodes in the tree <= 2000
        #   - -1000 <= Node.val <= 1000
        
        # Approach:
        # - Create an array called levels = [[root]] with [root] already 
        #   loaded in as a singleton array - this holds nodes not ints
        # - While True:
        #   - Create an int array called currentLevel = []
        #   - Iterate through the top array in the stack from L to R
        #     and per node within that array:
        #     - If left child of this node is not Null:
        #       - currentLevel.append(left)
        #     - If right child of this node is not Null:
        #       - currentLevel.append(right)
        #   - If currentLevel is empty:
        #     - Break the loop
        #   - levels.append(currentLevel)
        # - Iterate through the stack and make an int replica of it

        if not root:
            return []
        levels = [[root]]
        while True:
            currentLevel = []
            for node in levels[-1]:
                if node.left:
                    currentLevel.append(node.left)
                if node.right:
                    currentLevel.append(node.right)
            if not currentLevel:
                break
            levels.append(currentLevel)
        intLevels = [[node.val for node in level] for level in levels]
        return intLevels
