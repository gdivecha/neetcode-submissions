# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        currentNode = head
        previousNode = None
        while currentNode:
            nextNode = currentNode.next
            currentNode.next = previousNode
            previousNode = currentNode
            currentNode = nextNode
        return previousNode

    def reorderList(self, head: Optional[ListNode]) -> None:
        # 1. Traverse through the list to get to the midway point
        # 2. Reverse the second half of th elist
        # 3. Weave both halves together 

        slow = head
        fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next

        second = slow.next
        reversedSecond = self.reverseList(second)
        slow.next = None

        currentFirst = head
        currentSecond = reversedSecond

        # 2,4 and 8,6
        while currentFirst and currentSecond:
            nextFirst = currentFirst.next
            nextSecond = currentSecond.next
            currentFirst.next = currentSecond
            currentSecond.next = nextFirst
            currentFirst = nextFirst
            currentSecond = nextSecond


         

         