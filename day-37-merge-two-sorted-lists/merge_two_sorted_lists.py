# LeetCode #21: Merge Two Sorted Lists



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


# Helper function to convert linked list to list
def linked_list_to_list(head):
    result = []

    while head:
        result.append(head.val)
        head = head.next

    return result


# Approach 1: Brute Force
# Time: O((m+n) log(m+n))
# Space: O(m+n)

def merge_two_lists_brute(list1, list2):
    values = []

    while list1:
        values.append(list1.val)
        list1 = list1.next

    while list2:
        values.append(list2.val)
        list2 = list2.next

    values.sort()

    return create_linked_list(values)


# Approach 2: Iterative (Two Pointers)
# Time: O(m+n)
# Auxiliary Space: O(1)

def merge_two_lists_optimized(list1, list2):
    dummy = ListNode(-1)
    current = dummy

    while list1 and list2:
        if list1.val <= list2.val:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2
            list2 = list2.next

        current = current.next

    if list1:
        current.next = list1
    else:
        current.next = list2

    return dummy.next


def main():
    test_cases = [
        ([1, 2, 4], [1, 3, 4]),
        ([], []),
        ([], [0]),
        ([1, 3, 5], [2, 4, 6]),
        ([1, 2, 3], [4, 5, 6]),
        ([5], [1, 2, 3])
    ]

    for values1, values2 in test_cases:
        list1 = create_linked_list(values1)
        list2 = create_linked_list(values2)

        # Brute Force
        result1 = merge_two_lists_brute(
            create_linked_list(values1),
            create_linked_list(values2)
        )

        # Optimized
        result2 = merge_two_lists_optimized(list1, list2)

        print("List 1:", values1)
        print("List 2:", values2)
        print("Brute Force:", linked_list_to_list(result1))
        print("Optimized:", linked_list_to_list(result2))
        print("-" * 40)


if __name__ == "__main__":
    main()