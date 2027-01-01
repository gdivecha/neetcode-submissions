# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # Expectations:
        # - Requirements:
        #   - Given a root of a BST that fulfils all BST criteria
        #     inherently, find the deepest ancestor or node whos subtree
        #     contains both p and q and this node can also be either p 
        #     or q themselves
        # - Constraints:
        #   - 2 <= The number of nodes in the tree <= 10,000
        #   - -100,000 <= Node.val <= 100,000
        #   - p != q
        #   - p and q will both exist in the BST.
        
        # Pseudocode:
        # - Create 3 arrays called:
        #   - pDFS = []
        #   - qDFS = []
        #   - stack = [root] where root is loaded in already
        # - While stack is not empty:
        #   - current = stack.pop()
        #   - pDFS.append(current.val)
        #   - If current.val == p:
        #     - Clean stack by stack = []
        #     - break
        #   - Otherwise if not:
        #     - If current.right is not Null:
        #       - stack.append(current.right)
        #     - If current.left is not Null:
        #       - stack.append(current.left)
        # - Same while loop but for qDFS
        # - Iterate through btoh qDFS and pDFS simultaneously:
        #   - If either one's max length has been reached:
        #     - If the values of both at i are the same:
        #       - return the value at i-1 of the one that has been reached
        #   - Otherwise if pDFS[i] != qDFS[i]:
        #     - return the value of both at i-1
        #   - So there are 2 instance where i-1 needs to be returned
        #     - When i is out of bounds for either
        #     - When ith element exists but both values are different

        # pDFS = []
        # qDFS = []
        # stack = [root]

        # while stack:
        #     current = stack.pop()
        #     pDFS.append(current.val)
        #     if current.val == p:
        #         print("p found")
        #         break
        #     else:
        #         if current.right:
        #             stack.append(current.right)
        #         if current.left:
        #             stack.append(current.left)
        
        # stack = [root]

        # while stack:
        #     current = stack.pop()
        #     qDFS.append(current.val)
        #     if current.val == q:
        #         break
        #     else:
        #         if current.right:
        #             stack.append(current.right)
        #         if current.left:
        #             stack.append(current.left)

        # print(pDFS)
        # print(qDFS)
        # return root

        # - I realized something - Usig this approach does not grarantee 
        #   that the proper backtracking chain is preserved because
        #   of the fact that each node traversed is recorded, not the
        #   parent in each correct subtree on its way to the targeted node
        # - So, I think the best approach is that since this is a BST
        #   in its correct valid BST form, we can deploy this approach

        # Pseudocode:
        # - pDFS, qDFS = both []
        # - current = root
        # - While True: // This works since the value must
        #                              exist within the BST so Null check
        #                              is not needed given that the actual
        #                              node would be exited before
        #                              a Null is reached anyways like
        #                              we'll see below
        #   - pDFS.append(current)
        #   - If current.val < p:
        #     - current = current.right
        #   - Else if current.val > p:
        #     - current = current.left
        #   - Else if current.val == p:
        #     - break
        # - Do the same while loop but for qDFS
        # - Then do the traversing both pDFS and qDFS like before
        
        pBinarySearch = []
        qBinarySearch = []

        current = root
        while True:
            pBinarySearch.append(current)
            if current.val < p.val:
                current = current.right
            elif current.val > p.val:
                current = current.left
            else:
                break
        
        current = root
        while True:
            qBinarySearch.append(current)
            if current.val < q.val:
                current = current.right
            elif current.val > q.val:
                current = current.left
            else:
                break
        
        i = 1
        while True:
            if (i > (len(pBinarySearch) - 1)):
                return pBinarySearch[i-1]
            if (i > (len(qBinarySearch) - 1)):
                return qBinarySearch[i-1]
            elif pBinarySearch[i].val != qBinarySearch[i].val:
                return pBinarySearch[i-1]
            i += 1