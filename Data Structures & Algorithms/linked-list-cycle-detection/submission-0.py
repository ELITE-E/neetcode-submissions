# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # seen  = set ()
        # curr = head 

        # while curr : #not null
        #     if curr in seen :
        #         return True
        #     seen.add(curr)
        #     curr = curr.next
        # return False  

        slow = fast = head

        while fast and fast.next :
            slow = slow.next 
            fast = fast.next.next

            if  slow == fast :
                return True

        return False  


            