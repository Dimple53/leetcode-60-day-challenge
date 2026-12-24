#Leetcode #133. Clone Graph
#https://leetcode.com/problems/clone-graph/


from collections import deque


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


# Approach 1: DFS + Hash Map
def clone_graph_dfs(node):
    if not node:
        return None

    old_to_new = {}

    def dfs(current):
        if current in old_to_new:
            return old_to_new[current]

        clone = Node(current.val)
        old_to_new[current] = clone

        for neighbor in current.neighbors:
            clone.neighbors.append(dfs(neighbor))

        return clone

    return dfs(node)


# Approach 2: BFS + Hash Map
def clone_graph_bfs(node):
    if not node:
        return None

    old_to_new = {
        node: Node(node.val)
    }

    queue = deque([node])

    while queue:
        current = queue.popleft()

        for neighbor in current.neighbors:

            if neighbor not in old_to_new:
                old_to_new[neighbor] = Node(neighbor.val)
                queue.append(neighbor)

            old_to_new[current].neighbors.append(
                old_to_new[neighbor]
            )

    return old_to_new[node]


# Build an undirected graph from adjacency list
def build_graph(adjacency_list):
    if not adjacency_list:
        return None

    nodes = {
        i + 1: Node(i + 1)
        for i in range(len(adjacency_list))
    }

    for i, neighbors in enumerate(adjacency_list):
        for neighbor in neighbors:
            nodes[i + 1].neighbors.append(nodes[neighbor])

    return nodes[1]


# Convert graph into adjacency list
def graph_to_adjacency_list(node):
    if not node:
        return []

    visited = set()
    queue = deque([node])
    result = {}

    while queue:
        current = queue.popleft()

        if current in visited:
            continue

        visited.add(current)

        result[current.val] = sorted(
            neighbor.val for neighbor in current.neighbors
        )

        for neighbor in current.neighbors:
            if neighbor not in visited:
                queue.append(neighbor)

    return [
        result[i]
        for i in sorted(result)
    ]


def main():
    test_cases = [
        [[2, 4], [1, 3], [2, 4], [1, 3]],
        [[]],
        [],
        [[2], [1, 3], [2]]
    ]

    for i, adjacency_list in enumerate(test_cases, 1):

        original = build_graph(adjacency_list)

        dfs_clone = clone_graph_dfs(original)
        bfs_clone = clone_graph_bfs(original)

        dfs_result = graph_to_adjacency_list(dfs_clone)
        bfs_result = graph_to_adjacency_list(bfs_clone)

        print(f"Test Case {i}:")
        print("Original:", adjacency_list)
        print("DFS Clone:", dfs_result)
        print("BFS Clone:", bfs_result)

        passed = (
            dfs_result == adjacency_list
            and bfs_result == adjacency_list
            and (
                original is None
                or (
                    dfs_clone is not original
                    and bfs_clone is not original
                )
            )
        )

        print("Passed:", passed)
        print("-" * 45)


if __name__ == "__main__":
    main()
