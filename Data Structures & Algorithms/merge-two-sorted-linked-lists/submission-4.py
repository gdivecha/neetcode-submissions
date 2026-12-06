# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Expectations:
        # - Requirements:
        #   - Given heads of 2 sorted linked lists list1 and list2
        #   - Merge 2 lists into 1 sorted lists and return head of
        #     new sorted linked list
        #   - New list made up of nodes from list1 and list2
        # - Constraints:
        #   - 0 <= The length of the each list <= 100
        #   - -100 <= Node.val <= 100
        # - Extended Logic:
        #   - I notice that in list1 = [1,2,4], list2 = [1,3,5],
        #     if a list2 value is equal to list1 value, we pick
        #     the list2 value

        dummy = ListNode()
        tail = dummy

        while list1 and list2:
            if list2.val <= list1.val:
                tail.next = list2
                list2 = list2.next
            else:
                tail.next = list1
                list1 = list1.next
            tail = tail.next
        
        tail.next = list1 if list1 else list2
        
        return dummy.next
