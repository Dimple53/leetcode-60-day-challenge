#Leetcode #235. Lowest Common Ancestor of a Binary Search Tree
#https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Build a BST
def insert(root, val):
    if root is None:
        return TreeNode(val)

    if val < root.val:
        root.left = insert(root.left, val)
    else:
        root.right = insert(root.right, val)

    return root


def build_bst(values):
    root = None
    for val in values:
        if val is not None:
            root = insert(root, val)
    return root


def find_node(root, val):
    while root:
        if root.val == val:
            return root
        elif val < root.val:
            root = root.left
        else:
            root = root.right
    return None


# Approach 1: Brute Force - General Binary Tree Recursion
def lca_brute_force(root, p, q):
    if root is None or root == p or root == q:
        return root

    left = lca_brute_force(root.left, p, q)
    right = lca_brute_force(root.right, p, q)

    if left and right:
        return root

    return left if left else right


# Approach 2: Optimized - Use BST Property
def lca_optimized(root, p, q):
    while root:
        if p.val < root.val and q.val < root.val:
            root = root.left

        elif p.val > root.val and q.val > root.val:
            root = root.right

        else:
            return root

    return None


def main():
    test_cases = [
        ([6, 2, 8, 0, 4, 7, 9, 3, 5], 2, 8, 6),
        ([6, 2, 8, 0, 4, 7, 9, 3, 5], 2, 4, 2),
        ([2, 1], 2, 1, 2),
        ([5, 3, 8, 2, 4, 7, 9], 2, 4, 3),
        ([10, 5, 15, 3, 7, 12, 18], 3, 7, 5),
    ]

    for i, (values, p_val, q_val, expected) in enumerate(test_cases, 1):
        root = build_bst(values)

        p = find_node(root, p_val)
        q = find_node(root, q_val)

        brute_result = lca_brute_force(root, p, q)
        optimized_result = lca_optimized(root, p, q)

        print(f"Test Case {i}:")
        print("Brute Force:", brute_result.val if brute_result else None)
        print("Optimized:", optimized_result.val if optimized_result else None)
        print("Expected:", expected)
        print("Passed:", (
            brute_result is not None
            and optimized_result is not None
            and brute_result.val == expected
            and optimized_result.val == expected
        ))
        print("-" * 40)


if __name__ == "__main__":
    main()
