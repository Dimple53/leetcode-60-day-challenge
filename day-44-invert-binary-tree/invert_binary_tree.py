#Leetcode 226. Invert Binary Tree
#https://leetcode.com/problems/invert-binary-tree/


from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Helper: Build binary tree from level-order values.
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


# Helper: Convert tree to level-order list.
def tree_to_list(root):
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        node = queue.popleft()

        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)

    # Remove trailing None values.
    while result and result[-1] is None:
        result.pop()

    return result


# Approach 1: Recursive DFS
def invert_tree_dfs(root):
    if not root:
        return None

    root.left, root.right = root.right, root.left

    invert_tree_dfs(root.left)
    invert_tree_dfs(root.right)

    return root


# Approach 2: Iterative BFS
def invert_tree_bfs(root):
    if not root:
        return None

    queue = deque([root])

    while queue:
        node = queue.popleft()

        node.left, node.right = node.right, node.left

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)

    return root


def main():
    test_cases = [
        [4, 2, 7, 1, 3, 6, 9],
        [2, 1, 3],
        [],
        [1],
        [1, 2, 3],
        [1, 2, None, 3]
    ]

    for values in test_cases:
        root1 = create_binary_tree(values)
        root2 = create_binary_tree(values)

        dfs_result = invert_tree_dfs(root1)
        bfs_result = invert_tree_bfs(root2)

        print("Original:", values)
        print("DFS Result:", tree_to_list(dfs_result))
        print("BFS Result:", tree_to_list(bfs_result))
        print("-" * 40)


if __name__ == "__main__":
    main()