
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def sortList(self, head):
        if not head or not head.next:
            return head

     
        n = 0
        cur = head
        while cur:
            n += 1
            cur = cur.next

        d = ListNode(0, head)
        size = 1

       
        while size < n:
            cur = d.next
            tail = d

            while cur:
                left = cur
                right = self.split(left, size)
                cur = self.split(right, size)

                merged_head, merged_tail = self.merge(left, right)
                tail.next = merged_head
                tail = merged_tail

            size *= 2

        return d.next

    def split(self, head, size):
        if not head:
            return None
        for _ in range(size - 1):
            if not head.next:
                return None
            head = head.next
        nxt = head.next
        head.next = None
        return nxt

    def merge(self, a, b):
        d = tail = ListNode()

        while a and b:
            if a.val < b.val:
                tail.next = a
                a = a.next
            else:
                tail.next = b
                b = b.next
            tail = tail.next

        tail.next = a or b

        while tail.next:
            tail = tail.next

        return d.next, tail



    def build_list(arr):
        head = None
        for x in reversed(arr):
            head = ListNode(x, head)
        return head


    def print_list(h):
        while h:
            print(h.val, end=" ")
            h = h.next
        print()

    arr =  [4,2,1,3]
    head = build_list(arr)

    print("Before sort:")
    print_list(head)

    sorted_head = Solution().sortList(head)

    print("After sort:")
    print_list(sorted_head)
