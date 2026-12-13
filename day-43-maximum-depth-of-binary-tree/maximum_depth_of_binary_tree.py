#Leetcode #104. Maximum Depth of Binary Tree
#https://leetcode.com/problems/maximum-depth-of-binary-tree/

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# Helper: Build a binary tree from level-order values.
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


# Approach 1: Recursive DFS
def max_depth_dfs(root):
    if not root:
        return 0

    left_depth = max_depth_dfs(root.left)
    right_depth = max_depth_dfs(root.right)

    return 1 + max(left_depth, right_depth)


# Approach 2: Iterative BFS
def max_depth_bfs(root):
    if not root:
        return 0

    queue = deque([root])
    depth = 0

    while queue:
        level_size = len(queue)
        depth += 1

        for _ in range(level_size):
            node = queue.popleft()

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

    return depth


def main():
    test_cases = [
        [3, 9, 20, None, None, 15, 7],
        [1, None, 2],
        [],
        [1],
        [1, 2, 3, 4, 5],
        [1, 2, None, 3, None, 4]
    ]

    for values in test_cases:
        root = create_binary_tree(values)

        dfs_result = max_depth_dfs(root)
        bfs_result = max_depth_bfs(root)

        print("Input:", values)
        print("DFS (Recursive):", dfs_result)
        print("BFS (Iterative):", bfs_result)
        print("-" * 40)


if __name__ == "__main__":
    main()