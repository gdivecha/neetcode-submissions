# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def preorderTraversal(self, node: Optional[TreeNode], nodeRep: Optional[int]) -> None:
        if node:
            nodeRep.append(node.val)
            self.preorderTraversal(node.left,nodeRep)
            self.preorderTraversal(node.right,nodeRep)
        else:
            nodeRep.append(None)

    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        rootRepresentation = []
        subrootRepresentation = []
        self.preorderTraversal(root,rootRepresentation)
        self.preorderTraversal(subRoot,subrootRepresentation)
        subrootRepLen = len(subrootRepresentation)
        for i in range(len(rootRepresentation) - subrootRepLen + 1):
            if rootRepresentation[i:i+subrootRepLen] == subrootRepresentation:
                return True
        return False