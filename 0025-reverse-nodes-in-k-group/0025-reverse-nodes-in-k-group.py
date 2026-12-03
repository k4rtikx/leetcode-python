class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or k <= 1:
            return head

        dummy = ListNode(0)
        dummy.next = head
        prev_tail = dummy

        while True:
            # Find the kth node
            kth = prev_tail
            for _ in range(k):
                kth = kth.next
                if not kth:
                    return dummy.next

            group_start = prev_tail.next
            next_group = kth.next

            # Reverse the group
            prev = next_group
            current = group_start

            while current != next_group:
                next_node = current.next
                current.next = prev
                prev = current
                current = next_node

            # Connect the reversed group
            prev_tail.next = kth
            prev_tail = group_start

        return dummy.next