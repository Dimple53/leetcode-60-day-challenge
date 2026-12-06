# LeetCode #206: Reverse Linked List



# Linked List Node
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# Helper function to create a linked list
def create_linked_list(values):
    dummy = ListNode()
    current = dummy

    for value in values:
        current.next = ListNode(value)
        current = current.next

    return dummy.next


# Helper function to display linked list
def print_linked_list(head):
    values = []

    while head:
        values.append(str(head.val))
        head = head.next

    print(" -> ".join(values) if values else "Empty List")


# Approach 1: Recursive
# Time: O(n)
# Space: O(n) due to recursion stack

def reverse_list_recursive(head):
    if head is None or head.next is None:
        return head

    new_head = reverse_list_recursive(head.next)

    head.next.next = head
    head.next = None

    return new_head


# Approach 2: Iterative
# Time: O(n)
# Space: O(1)

def reverse_list_iterative(head):
    prev = None
    current = head

    while current:
        next_node = current.next
        current.next = prev

        prev = current
        current = next_node

    return prev


def main():
    test_cases = [
        [1, 2, 3, 4, 5],
        [1, 2],
        [],
        [1],
        [10, 20, 30]
    ]

    for values in test_cases:
        print("Original List:", values)

        # Test recursive approach
        head1 = create_linked_list(values)
        reversed1 = reverse_list_recursive(head1)
        print("Recursive:", end=" ")
        print_linked_list(reversed1)

        # Test iterative approach
        head2 = create_linked_list(values)
        reversed2 = reverse_list_iterative(head2)
        print("Iterative:", end=" ")
        print_linked_list(reversed2)

        print("-" * 40)


if __name__ == "__main__":
    main()