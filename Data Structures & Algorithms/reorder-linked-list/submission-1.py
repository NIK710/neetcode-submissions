# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if(head.next == None or head.next.next==None):
            return

        slow = head
        fast = head

        while(fast != None and fast.next != None):
            slow = slow.next
            fast = fast.next.next

        mid = slow.next
        slow.next = None

        curr = mid
        while (mid.next != None):
            temp = mid.next
            mid.next = temp.next
            temp.next = curr
            curr = temp

        head2 = curr

        curr = head
        curr2 = head2
        
        while (curr2 != None):
            temp = curr.next
            curr.next = curr2
            curr = temp

            temp = curr2.next
            curr2.next = curr
            curr2 = temp





