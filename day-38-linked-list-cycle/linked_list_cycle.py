#Leetcode #141 - Linked List Cycle
#https://leetcode.com/problems/linked-list-cycle/

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


# Helper: Create a linked list and optionally add a cycle.
def create_linked_list(values, pos=-1):
    if not values:
        return None

    nodes = [ListNode(value) for value in values]

    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]

    if pos != -1:
        nodes[-1].next = nodes[pos]

    return nodes[0]


# Brute Force: Use a set to track visited nodes.
def has_cycle_brute_force(head):
    visited = set()
    current = head

    while current:
        if current in visited:
            return True

        visited.add(current)
        current = current.next

    return False


# Optimized: Floyd's Cycle Detection Algorithm.
def has_cycle_optimized(head):
    slow = head
    fast = head

    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False


def main():
    test_cases = [
        ([3, 2, 0, -4], 1),
        ([1, 2], 0),
        ([1], -1),
        ([], -1),
        ([1, 2, 3, 4, 5], -1),
        ([1, 2, 3, 4, 5], 2),
    ]

    for values, pos in test_cases:
        head = create_linked_list(values, pos)

        brute_result = has_cycle_brute_force(head)
        optimized_result = has_cycle_optimized(head)

        print("Input:", values, "| Cycle position:", pos)
        print("Brute Force:", brute_result)
        print("Optimized:", optimized_result)
        print("-" * 40)


if __name__ == "__main__":
    main()