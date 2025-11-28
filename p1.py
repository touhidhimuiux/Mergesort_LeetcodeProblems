class ListNode:
    def __init__(store, val=0, next=None):
        store.val = val
        store.next = next

class Solution:
    def mergeTwoLists(store, l1, l2):
        temp = ListNode()
        cur = temp

        while l1 and l2:
            if l1.val <= l2.val:
                cur.next = l1
                l1 = l1.next
            else:
                cur.next = l2
                l2 = l2.next
            cur = cur.next

        cur.next = l1 or l2
        return temp.next

def create(arr):
    if not arr: return None
    head = ListNode(arr[0])
    cur = head
    for x in arr[1:]:
        cur.next = ListNode(x)
        cur = cur.next
    return head

def show(head):
    while head:
        print(head.val, end=" ")
        head = head.next
    print()

# Test
l1 = create([1, 2, 4])
l2 = create([1, 3, 4])

ans = Solution().mergeTwoLists(l1, l2)
show(ans)
