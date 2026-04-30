class Solution:
    def removeNthFromEnd(self, head, n):
        dummy = ListNode(0)
        dummy.next = head
        
        fast = dummy
        slow = dummy
        
        # move fast n+1 steps
        for _ in range(n + 1):
            fast = fast.next
        
        # move both until fast reaches end
        while fast:
            fast = fast.next
            slow = slow.next
        
        # delete node
        slow.next = slow.next.next
        
        return dummy.next