# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # Expectations:
        # - Requirements:
        #   - Given beginning of list head
        #   - Return true if there is a cycle in the list and false otherwise
        #   - Cycle = If at least 1 node in list can be visited again by following next
        # - Constraints:
        #   - 0 <= Length of the list <= 1000
        #   - -1000 <= Node.val <= 1000
        #   - index is -1 or a valid index in the linked list
        # - Extended Logic:
        #   - If there is a pointer that traverses 2 nodes at a time and a pointer that
        #     traverses 1 node at a time, if they ever point to the same node at some point
        #     then that reveals that there is a cycle in the linked list
        #     - This is called the turtle and hare method
        
        # Pseudocode:
        # - If head is Null:
        #   - Return false
        # - tortoise, hare = head
        # - while neither tortoise nor hare is Null:
        #   - tortoise = tortoise.next
        #   - if hare.next is not Null:
        #     - hare = hare.next.next
        #   - If tortoise is hare:
        #     - return true
        # - Return false

        if head is None:
            return False
        tortoise = head
        hare = head
        while tortoise.next and hare.next and hare.next.next:
            tortoise = tortoise.next
            hare = hare.next.next
            if tortoise is hare:
                return True
        return False