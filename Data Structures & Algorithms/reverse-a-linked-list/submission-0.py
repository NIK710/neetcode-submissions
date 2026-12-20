# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if(head==None):
            return None

        curr = head
        while(head.next != None):
            
            temp = head.next
            head.next = temp.next
            temp.next = curr
            curr = temp

        return curr