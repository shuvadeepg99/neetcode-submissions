# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:

        res = []

        curr=head

        while curr:
            res.append(curr)
            curr=curr.next
        idx = len(res)-n

        if idx==0:
            return head.next
        else:
            res[idx-1].next=res[idx].next

        return head        