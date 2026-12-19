#Leetcode #733. Flood Fill
#https://leetcode.com/problems/flood-fill/


from collections import deque


# Approach 1: BFS (Queue)
def flood_fill_bfs(image, sr, sc, color):
    rows = len(image)
    cols = len(image[0])
    original_color = image[sr][sc]

    if original_color == color:
        return image

    queue = deque([(sr, sc)])
    image[sr][sc] = color

    directions = [
        (-1, 0),  # Up
        (1, 0),   # Down
        (0, -1),  # Left
        (0, 1)    # Right
    ]

    while queue:
        r, c = queue.popleft()

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            if (0 <= nr < rows and
                0 <= nc < cols and
                image[nr][nc] == original_color):

                image[nr][nc] = color
                queue.append((nr, nc))

    return image


# Approach 2: DFS (Iterative Stack)
def flood_fill_dfs(image, sr, sc, color):
    rows = len(image)
    cols = len(image[0])
    original_color = image[sr][sc]

    if original_color == color:
        return image

    stack = [(sr, sc)]
    image[sr][sc] = color

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while stack:
        r, c = stack.pop()

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            if (0 <= nr < rows and
                0 <= nc < cols and
                image[nr][nc] == original_color):

                image[nr][nc] = color
                stack.append((nr, nc))

    return image


def main():
    test_cases = [
        (
            [[1, 1, 1], [1, 1, 0], [1, 0, 1]],
            1, 1, 2,
            [[2, 2, 2], [2, 2, 0], [2, 0, 1]]
        ),
        (
            [[0, 0, 0], [0, 0, 0]],
            0, 0, 0,
            [[0, 0, 0], [0, 0, 0]]
        ),
        (
            [[0, 0, 0], [0, 1, 1]],
            1, 1, 1,
            [[0, 0, 0], [0, 1, 1]]
        ),
        (
            [[1, 1, 0], [1, 0, 0], [1, 1, 1]],
            0, 0, 3,
            [[3, 3, 0], [3, 0, 0], [3, 3, 3]]
        ),
        (
            [[5]],
            0, 0, 7,
            [[7]]
        )
    ]

    for i, (image, sr, sc, color, expected) in enumerate(test_cases, 1):
        bfs_image = [row[:] for row in image]
        dfs_image = [row[:] for row in image]

        bfs_result = flood_fill_bfs(bfs_image, sr, sc, color)
        dfs_result = flood_fill_dfs(dfs_image, sr, sc, color)

        print(f"Test Case {i}:")
        print("BFS Result:", bfs_result)
        print("DFS Result:", dfs_result)
        print("Expected:", expected)
        print("Passed:", bfs_result == expected and dfs_result == expected)
        print("-" * 50)


if __name__ == "__main__":
    main()
