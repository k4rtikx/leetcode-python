class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None or k <= 1:
            return head

        current = head
        start = head
        prev_tail = None

        while current:
            # Find the kth node
            reverse_node = current
            count = 1

            while count < k and reverse_node:
                reverse_node = reverse_node.next
                count += 1

            if reverse_node is None:
                break

            # Store the node after this group
            store = reverse_node.next

            # Reverse the current group
            prev = None

            while current != store:
                next_node = current.next
                current.next = prev
                prev = current
                current = next_node

            # Connect the reversed group
            if prev_tail:
                prev_tail.next = prev
            else:
                head = prev

            start.next = store

            # Move to the next group
            prev_tail = start
            start = store
            current = store

        return head