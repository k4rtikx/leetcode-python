# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        if head is None or head.next is None:
            return head
        slow = head
        fast = head.next
        while fast and fast.next :
            fast = fast.next.next
            slow = slow.next
        right = slow.next
        slow.next = None
        left = self.sortList(head)
        right = self.sortList(right)
        return self.merge(left,right)

    def merge(self,left,right):
        dummy = ListNode(-1)  #node(-1)
        temp=dummy
        i= left 
        j= right
        while i and j:
            if i.val<=j.val:
                dummy.next= i
                dummy= dummy.next
                i=i.next
            else:
                dummy.next = j
                dummy= dummy.next
                j=j.next
        while i:
            dummy.next= i 
            dummy = dummy.next 
            i=i.next
        while j:
            dummy.next= j
            dummy = dummy.next 
            j=j.next
        head= temp.next
        return head