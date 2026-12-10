# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Expectations:
        # - Requirments:
        #   - Given head of a linked list and an integer n
        #   - Remove nth node from end of list and return its head
        # - Constraints:
        #   - The number of nodes in the list is sz.
        #   - 1 <= sz <= 30
        #   - 0 <= Node.val <= 100
        #   - 1 <= n <= sz
        
        dummy = ListNode()
        dummy.next = head 
        # 0 -> 1 -> 2 -> 3 -> 4 -> Null in e.g. head = [1,2,3,4]
        # 0 -> 5 -> Null in e.g. head = [5]
        current = dummy

        window = 0
        nodeToTrack = dummy

        while current is not None:
            current = current.next
            if window < (n+1): # window < 3 in e.g. head = [1,2,3,4] and n = 2
                window += 1
            elif window == (n+1):
                nodeToTrack = nodeToTrack.next
        
        nodeToTrack.next = nodeToTrack.next.next

        return dummy.next


        