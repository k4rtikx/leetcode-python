class Solution:
    def copyRandomList(self, head):
        if head is None:
            return None
        # Step 1: Insert copied nodes after original nodes
        temp = head
        while temp:
            newnode = Node(temp.val)
            newnode.next = temp.next
            temp.next = newnode
            temp = newnode.next

        # Step 2: Connect random pointers
        temp = head
        while temp:
            if temp.random:
                temp.next.random = temp.random.next
            temp = temp.next.next
            
        # Step 3: Separate original and copied linked lists
        temp = head
        copy_head = head.next
        while temp:
            copy = temp.next
            temp.next = copy.next
            if copy.next:
                copy.next = copy.next.next
            temp = temp.next
        return copy_head