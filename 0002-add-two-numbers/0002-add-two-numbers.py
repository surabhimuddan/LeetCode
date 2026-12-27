# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)  # Placeholder node to easily return the head later
        curr = dummy
        carry = 0

        # Continue as long as there are nodes left or a remaining carry
        while l1 or l2 or carry:
            # Get values from the current nodes (use 0 if a list has ended)
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            # Calculate the sum and new carry
            total = val1 + val2 + carry
            carry = total // 10
            digit = total % 10

            # Attach the new digit node to the result list
            curr.next = ListNode(digit)
            curr = curr.next

            # Move to the next nodes if available
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        return dummy.next
