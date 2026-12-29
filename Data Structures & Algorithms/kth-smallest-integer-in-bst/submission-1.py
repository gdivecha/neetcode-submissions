# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # Expectations:
        # - Requirements:
        #   - Given the root of a BST, and an integer k, return the
        #     kth smallest value (1-indexed) in the tree
        #   - We assume a tree given is already a BST:
        #     - Left subtree of every node contains only nodes with keys
        #       less than node's key
        #     - Right subtree of every node contains only nodes with keys
        #       greater than node's key
        #     - Both the left and right subtrees are also BSTs
        # - Constraints:
        #   - 1 <= k <= The number of nodes in the tree <= 10,000
        #   - 0 <= Node.val <= 10,000

        # Approaches:
        # - The easiest approach for me would probably be to create a new
        #   array and traverse the tree in an inorder fashion and
        #   append the value of each node to that array
        #   - Then red through the array from left to right and find
        #     kth smallest number
        #   - Seems a bit too easy
        # - An approach that I thought of involves using a stack
        #   and only works given the fact that the tree is a BST strictly
        
        # Pseudocode:
        # - Create 2 stacks:
        #   - tracker = []
        #   - tree = []
        # - Preload root into the tree so tree = [root] at the beginning
        # - Create 2 int vars called:
        #   - lowest = root.val
        #   - highest = root.val
        # - While tree is not empty:
        #   - node = tree.pop() which gives you the top node sitting in
        #     the stack
        #   - If node.right is not Null:
        #     - tree.append(node.right)
        #   - If node.left is not Null:
        #     - tree.append(node.left)
        #   - numberInbetween = None
        #   - If node.val < lowest:
        #     - lowest = node.val
        #   - Else if node.val > highest:
        #     - highest = node.val
        #   - Else if lowest < node.val < highest:
        #     - This means it's a number in between:
        #     - numberInbetween = node.val
        #   - tracker.append(lowest, highest, numberInbetween)
        # - Create an int called currentNum = tree[-1][0]
        # - Create an array called ascendingVals = [currentNum]
        # - Traverse through tree from top to bottom:
        #   - If tree[i][0] is not currentNum:
        #     - currentNum = tree[i][0]
        #     - ascendingVals.append(tree[i][0])
        # - Traverse through the tree from bottom to the top:
        #   - If tree[i][1] is the same as currentNum
        #     and tree[i][2] is not None:
        #     - ascendingVals.pop()
        #     - ascendingVals.append(tree[i][2])
        #     - ascendingVals.append(currentNum)
        #   - Else if tree[i][1] is not the same as currentNum:
        #     - currentNum = tree[i][1]
        #     - ascendingVals.append(tree[i][1])
        # - Traverse through ascendingVals from left to right and
        #   decrement k by 1 each element and once it reaches 1, return
        #   the elemnt at that point

        tracker = []
        tree = [root]
        lowest = root.val
        highest = root.val
        while tree:
            node = tree.pop()
            if node.right is not None:
                tree.append(node.right)
            if node.left is not None:
                tree.append(node.left)
            numberInbetween = None
            if node.val < lowest:
                lowest = node.val
            elif node.val > highest:
                highest = node.val
            elif lowest < node.val < highest:
                numberInbetween = node.val
            tracker.append([lowest, highest, numberInbetween])

        currentNum = tracker[-1][0]
        ascendingVals = [currentNum]
        for i in range(len(tracker) - 1, -1, -1):
            if tracker[i][0] != currentNum:
                currentNum = tracker[i][0]
                ascendingVals.append(tracker[i][0])
        for i in range(0,len(tracker)):
            if (tracker[i][1] == currentNum) and (tracker[i][2] is not None):
                ascendingVals.pop()
                ascendingVals.append(tracker[i][2])
                ascendingVals.append(currentNum)
            elif tracker[i][1] != currentNum:
                currentNum = tracker[i][1]
                ascendingVals.append(tracker[i][1])
        
        print(ascendingVals)

        index = k - 1
        return ascendingVals[index]
