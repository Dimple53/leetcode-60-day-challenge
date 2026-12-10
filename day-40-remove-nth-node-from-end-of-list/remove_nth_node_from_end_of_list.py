#Leetcode 19. Remove Nth Node From End of List
#https://leetcode.com/problems/remove-nth-node-from-end-of-list/

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def create_linked_list(values):
    dummy = ListNode(0)
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


def linked_list_to_list(head):
    result = []

    while head:
        result.append(head.val)
        head = head.next

    return result


# Brute Force: Count nodes, then remove the Nth node.
def remove_nth_brute_force(head, n):
    dummy = ListNode(0)
    dummy.next = head

    count = 0
    current = head

    while current:
        count += 1
        current = current.next

    position = count - n
    current = dummy

    for _ in range(position):
        current = current.next

    current.next = current.next.next

    return dummy.next


# Optimized: One-pass Two Pointers.
def remove_nth_optimized(head, n):
    dummy = ListNode(0)
    dummy.next = head

    slow = dummy
    fast = dummy

    for _ in range(n):
        fast = fast.next

    while fast.next:
        slow = slow.next
        fast = fast.next

    slow.next = slow.next.next

    return dummy.next


def main():
    test_cases = [
        ([1, 2, 3, 4, 5], 2),
        ([1], 1),
        ([1, 2], 1),
        ([1, 2], 2),
        ([1, 2, 3, 4, 5], 5),
        ([1, 2, 3, 4, 5], 1)
    ]

    for values, n in test_cases:
        head1 = create_linked_list(values)
        head2 = create_linked_list(values)

        brute_result = remove_nth_brute_force(head1, n)
        optimized_result = remove_nth_optimized(head2, n)

        print("Input:", values, "| n =", n)
        print("Brute Force:", linked_list_to_list(brute_result))
        print("Optimized:", linked_list_to_list(optimized_result))
        print("-" * 40)


if __name__ == "__main__":
    main()