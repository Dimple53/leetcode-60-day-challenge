#Leetcode #2. Add Two Numbers
#https://leetcode.com/problems/add-two-numbers/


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


# Brute Force: Convert lists to numbers, add, then rebuild.
def add_two_numbers_brute_force(l1, l2):
    num1 = 0
    num2 = 0
    multiplier = 1

    while l1:
        num1 += l1.val * multiplier
        multiplier *= 10
        l1 = l1.next

    multiplier = 1

    while l2:
        num2 += l2.val * multiplier
        multiplier *= 10
        l2 = l2.next

    total = num1 + num2

    if total == 0:
        return ListNode(0)

    dummy = ListNode(0)
    current = dummy

    while total > 0:
        digit = total % 10
        current.next = ListNode(digit)
        current = current.next
        total //= 10

    return dummy.next


# Optimized: Add digits directly using carry.
def add_two_numbers_optimized(l1, l2):
    dummy = ListNode(0)
    current = dummy
    carry = 0

    while l1 or l2 or carry:
        total = carry

        if l1:
            total += l1.val
            l1 = l1.next

        if l2:
            total += l2.val
            l2 = l2.next

        carry = total // 10
        digit = total % 10

        current.next = ListNode(digit)
        current = current.next

    return dummy.next


def main():
    test_cases = [
        ([2, 4, 3], [5, 6, 4]),
        ([0], [0]),
        ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]),
        ([1], [9, 9]),
        ([5], [5]),
        ([1, 8], [0])
    ]

    for values1, values2 in test_cases:
        l1 = create_linked_list(values1)
        l2 = create_linked_list(values2)

        brute = add_two_numbers_brute_force(l1, l2)
        optimized = add_two_numbers_optimized(
            create_linked_list(values1),
            create_linked_list(values2)
        )

        print("Input 1:", values1)
        print("Input 2:", values2)
        print("Brute Force:", linked_list_to_list(brute))
        print("Optimized:", linked_list_to_list(optimized))
        print("-" * 40)


if __name__ == "__main__":
    main()