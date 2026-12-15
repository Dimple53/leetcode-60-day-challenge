#Leetcode 100. Same Tree
#https://leetcode.com/problems/same-tree/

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


# Approach 1: Recursive DFS
def is_same_tree_dfs(p, q):
    if not p and not q:
        return True

    if not p or not q:
        return False

    if p.val != q.val:
        return False

    return (
        is_same_tree_dfs(p.left, q.left)
        and is_same_tree_dfs(p.right, q.right)
    )


# Approach 2: Iterative BFS
def is_same_tree_bfs(p, q):
    queue = deque([(p, q)])

    while queue:
        node1, node2 = queue.popleft()

        if not node1 and not node2:
            continue

        if not node1 or not node2:
            return False

        if node1.val != node2.val:
            return False

        queue.append((node1.left, node2.left))
        queue.append((node1.right, node2.right))

    return True


def main():
    test_cases = [
        ([1, 2, 3], [1, 2, 3]),
        ([1, 2], [1, None, 2]),
        ([1, 2, 1], [1, 1, 2]),
        ([], []),
        ([1], [1]),
        ([1, 2, 3], [1, 2, 4]),
        ([1, None, 2], [1, None, 2])
    ]

    for values1, values2 in test_cases:
        p = create_binary_tree(values1)
        q = create_binary_tree(values2)

        dfs_result = is_same_tree_dfs(p, q)
        bfs_result = is_same_tree_bfs(
            create_binary_tree(values1),
            create_binary_tree(values2)
        )

        print("Tree 1:", values1)
        print("Tree 2:", values2)
        print("DFS Result:", dfs_result)
        print("BFS Result:", bfs_result)
        print("-" * 40)


if __name__ == "__main__":
    main()