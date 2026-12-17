#Leetcode 98. Validate Binary Search Tree
#https://leetcode.com/problems/validate-binary-search-tree/


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Helper: Build binary tree from level-order values.
from collections import deque


def create_binary_tree(values):
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1

    while queue and i < len(values):
        current = queue.popleft()

        if i < len(values) and values[i] is not None:
            current.left = TreeNode(values[i])
            queue.append(current.left)
        i += 1

        if i < len(values) and values[i] is not None:
            current.right = TreeNode(values[i])
            queue.append(current.right)
        i += 1

    return root


# Approach 1: Inorder Traversal
def is_valid_bst_inorder(root):
    values = []

    def inorder(node):
        if not node:
            return

        inorder(node.left)
        values.append(node.val)
        inorder(node.right)

    inorder(root)

    for i in range(1, len(values)):
        if values[i] <= values[i - 1]:
            return False

    return True


# Approach 2: DFS with Range Validation
def is_valid_bst_optimized(root):
    def validate(node, low, high):
        if not node:
            return True

        if node.val <= low or node.val >= high:
            return False

        return (
            validate(node.left, low, node.val)
            and validate(node.right, node.val, high)
        )

    return validate(root, float('-inf'), float('inf'))


def main():
    test_cases = [
        [2, 1, 3],
        [5, 1, 4, None, None, 3, 6],
        [5, 4, 6, None, None, 3, 7],
        [1],
        [],
        [2, 2, 2],
        [5, 1, 7, 0, 6]
    ]

    for values in test_cases:
        root1 = create_binary_tree(values)
        root2 = create_binary_tree(values)

        inorder_result = is_valid_bst_inorder(root1)
        optimized_result = is_valid_bst_optimized(root2)

        print("Input:", values)
        print("Inorder Result:", inorder_result)
        print("Optimized Result:", optimized_result)
        print("-" * 40)


if __name__ == "__main__":
    main()