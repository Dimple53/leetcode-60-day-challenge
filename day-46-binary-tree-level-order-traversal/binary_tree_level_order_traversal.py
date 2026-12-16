#Leetcode #102. Binary Tree Level Order Traversal
#https://leetcode.com/problems/binary-tree-level-order-traversal/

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


# Approach 1: BFS - Iterative using Queue.
def level_order_bfs(root):
    if not root:
        return []

    result = []
    queue = deque([root])

    while queue:
        level_size = len(queue)
        current_level = []

        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node.val)

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

        result.append(current_level)

    return result


# Approach 2: DFS - Recursive.
def level_order_dfs(root):
    result = []

    def dfs(node, level):
        if not node:
            return

        if level == len(result):
            result.append([])

        result[level].append(node.val)

        dfs(node.left, level + 1)
        dfs(node.right, level + 1)

    dfs(root, 0)
    return result


def main():
    test_cases = [
        [3, 9, 20, None, None, 15, 7],
        [1],
        [],
        [1, 2, 3],
        [1, 2, 3, 4, 5, 6, 7],
        [1, 2, None, 3, None, 4]
    ]

    for values in test_cases:
        root = create_binary_tree(values)

        bfs_result = level_order_bfs(root)
        dfs_result = level_order_dfs(root)

        print("Input:", values)
        print("BFS Result:", bfs_result)
        print("DFS Result:", dfs_result)
        print("-" * 40)


if __name__ == "__main__":
    main()