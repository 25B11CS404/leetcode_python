import heapq

class Solution:
    def mergeKLists(self, lists):
        heap = []
        counter = 0  # to avoid comparison issues
        
        # push first node of each list
        for node in lists:
            if node:
                heapq.heappush(heap, (node.val, counter, node))
                counter += 1
        
        dummy = ListNode(0)
        cur = dummy
        
        while heap:
            val, _, node = heapq.heappop(heap)
            
            cur.next = node
            cur = cur.next
            
            if node.next:
                heapq.heappush(heap, (node.next.val, counter, node.next))
                counter += 1
        
        return dummy.next
