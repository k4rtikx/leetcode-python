# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None or head.next is None or k < 1:
            return head
        
        temp = head
        current = head

        length = 1
        while temp.next:
            length += 1
            temp = temp.next
            tail=temp
            
        k= k % length
        if k == 0:
            return head
        for _ in range(length-k-1):
            current=current.next
        #print(current.data)
        
        tail.next = head

        head = current.next 
        tail = current
        current.next = None
        return head