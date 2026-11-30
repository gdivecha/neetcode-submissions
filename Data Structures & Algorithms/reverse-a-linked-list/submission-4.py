# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Expectations:
        # - Requirements:
        #   - Given the head of a singly linked list
        #   - Revere the list and return the new beginning of the list
        # - Constraints:
        #   - 0 <= The length of the list <= 1000
        #   - -1000 <= Node.val <= 1000
        # - Samples:
        #   - e.g. head -> 0 -> 1 -> 2 -> 3 -> Null
        #     - Return head -> 3 -> 2 -> 1 -> 0 -> Null

        # - @ 0:
        #   - head -> 0
        #   - Is 0.next Null? NO -> reverseList(0.next)
        #     - @ 1:
        #       - head -> 1
        #       - Is 1.next Null? NO -> reverseList(1.next)
        #         - @ 2:
        #           - head -> 2
        #           - Is 2.next Null? NO -> reverseList(2.next)
        #             - @ 3:
        #               - head -> 3
        #               - Is 3.next Null? YES:
        #                 - Return head or 3
        #           - reverseList(2.next) yielded 3
        #           - 2.next.next = 2 -> 3.next = 2
        #           - 2.next = Null
        #           - Return 3
        #       - reverseList(1.next) yielded 3
        #       - 1.next.next = 1 -> 2.next = 1
        #       - 1.next = Null
        #       - Return 3
        #  - reverseList(0.next) yielded 3
        #  - 0.next.next = 0 -> 1.next = 0
        #  - 0.next = Null
        #  - Return 3

        # if head is None or head.next is None:
        #     return head
        # newHead = self.reverseList(head.next)
        # head.next.next = head
        # head.next = None
        # return newHead

        # Iterative approach:
        previousNode = None
        currentNode = head
        while currentNode:
            nextNode = currentNode.next
            currentNode.next = previousNode
            previousNode = currentNode
            currentNode = nextNode
        return previousNode


            

