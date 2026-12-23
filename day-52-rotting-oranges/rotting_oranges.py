# Leetcode #994. Rotting Oranges
# https://leetcode.com/problems/rotting-oranges/


from collections import deque

# Approach 1: Brute Force
def oranges_rotting_brute_force(grid):
    if not grid:
        return 0

    rows = len(grid)
    cols = len(grid[0])

    fresh = sum(
        1
        for row in grid
        for cell in row
        if cell == 1
    )

    minutes = 0

    while fresh > 0:
        newly_rotten = []

        for r in range(rows):
            for c in range(cols):

                if grid[r][c] == 2:
                    directions = [
                        (-1, 0),
                        (1, 0),
                        (0, -1),
                        (0, 1)
                    ]

                    for dr, dc in directions:
                        nr = r + dr
                        nc = c + dc

                        if (0 <= nr < rows and
                            0 <= nc < cols and
                            grid[nr][nc] == 1):

                            newly_rotten.append((nr, nc))

        if not newly_rotten:
            return -1

        for r, c in newly_rotten:
            if grid[r][c] == 1:
                grid[r][c] = 2
                fresh -= 1

        minutes += 1

    return minutes


# Approach 2: Optimized Multi-Source BFS
def oranges_rotting_bfs(grid):
    if not grid:
        return 0

    rows = len(grid)
    cols = len(grid[0])

    queue = deque()
    fresh = 0
    minutes = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c))
            elif grid[r][c] == 1:
                fresh += 1

    if fresh == 0:
        return 0

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    while queue and fresh > 0:

        for _ in range(len(queue)):
            r, c = queue.popleft()

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if (0 <= nr < rows and
                    0 <= nc < cols and
                    grid[nr][nc] == 1):

                    grid[nr][nc] = 2
                    fresh -= 1
                    queue.append((nr, nc))

        minutes += 1

    return minutes if fresh == 0 else -1


def main():
    test_cases = [
        (
            [[2, 1, 1], [1, 1, 0], [0, 1, 1]],
            4
        ),
        (
            [[2, 1, 1], [0, 1, 1], [1, 0, 1]],
            -1
        ),
        (
            [[0, 2]],
            0
        ),
        (
            [[1, 2]],
            1
        ),
        (
            [[0, 0], [0, 0]],
            0
        ),
        (
            [[2, 2], [1, 1]],
            1
        ),
        (
            [[1]],
            -1
        )
    ]

    for i, (grid, expected) in enumerate(test_cases, 1):

        brute_grid = [row[:] for row in grid]
        bfs_grid = [row[:] for row in grid]

        brute_result = oranges_rotting_brute_force(brute_grid)
        bfs_result = oranges_rotting_bfs(bfs_grid)

        print(f"Test Case {i}:")
        print("Brute Force:", brute_result)
        print("BFS:", bfs_result)
        print("Expected:", expected)
        print(
            "Passed:",
            brute_result == expected and bfs_result == expected
        )
        print("-" * 40)


if __name__ == "__main__":
    main()
