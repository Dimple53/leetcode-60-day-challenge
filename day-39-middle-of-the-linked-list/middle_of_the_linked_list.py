#Leetcode #876 - Middle of the Linked List
#https://leetcode.com/problems/middle-of-the-linked-list/


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def create_linked_list(values):
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


# Brute Force: Count nodes, then find the middle.
def middle_node_brute_force(head):
    count = 0
    current = head

    while current:
        count += 1
        current = current.next

    middle = count // 2
    current = head

    for _ in range(middle):
        current = current.next

    return current


# Optimized: Slow and Fast Pointers.
def middle_node_optimized(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    return slow


def main():
    test_cases = [
        [1, 2, 3, 4, 5],
        [1, 2, 3, 4, 5, 6],
        [1],
        [1, 2],
        [10, 20, 30, 40, 50, 60, 70]
    ]

    for values in test_cases:
        head = create_linked_list(values)

        brute = middle_node_brute_force(head)
        optimized = middle_node_optimized(head)

        print("Input:", values)
        print("Brute Force Middle:", brute.val)
        print("Optimized Middle:", optimized.val)
        print("-" * 40)


if __name__ == "__main__":
    main()