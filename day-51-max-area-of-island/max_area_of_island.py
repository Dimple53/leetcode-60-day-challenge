#Leetcode #695. Max Area of Island
#https://leetcode.com/problems/max-area-of-island/


from collections import deque


# Approach 1: BFS (Queue)
def max_area_bfs(grid):
    if not grid:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    max_area = 0

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] == 1:
                queue = deque([(r, c)])
                grid[r][c] = 0
                current_area = 0

                while queue:
                    row, col = queue.popleft()
                    current_area += 1

                    directions = [
                        (-1, 0),
                        (1, 0),
                        (0, -1),
                        (0, 1)
                    ]

                    for dr, dc in directions:
                        nr = row + dr
                        nc = col + dc

                        if (0 <= nr < rows and
                            0 <= nc < cols and
                            grid[nr][nc] == 1):

                            grid[nr][nc] = 0
                            queue.append((nr, nc))

                max_area = max(max_area, current_area)

    return max_area


# Approach 2: DFS (Recursive)
def max_area_dfs(grid):
    if not grid:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    max_area = 0

    def dfs(r, c):
        if (r < 0 or r >= rows or
            c < 0 or c >= cols or
            grid[r][c] == 0):
            return 0

        grid[r][c] = 0

        area = 1
        area += dfs(r - 1, c)
        area += dfs(r + 1, c)
        area += dfs(r, c - 1)
        area += dfs(r, c + 1)

        return area

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                current_area = dfs(r, c)
                max_area = max(max_area, current_area)

    return max_area


def main():
    test_cases = [
        (
            [
                [0, 0, 1, 0, 0],
                [0, 1, 1, 0, 0],
                [0, 0, 1, 0, 1],
                [0, 0, 0, 1, 1]
            ],
            5
        ),
        (
            [
                [1, 1, 0, 0],
                [1, 1, 0, 1],
                [0, 0, 1, 1]
            ],
            4
        ),
        (
            [[0, 0, 0], [0, 0, 0]],
            0
        ),
        (
            [[1, 1], [1, 1]],
            4
        ),
        (
            [[1, 0, 1], [0, 1, 0], [1, 0, 1]],
            1
        ),
        (
            [[1]],
            1
        )
    ]

    for i, (grid, expected) in enumerate(test_cases, 1):
        bfs_grid = [row[:] for row in grid]
        dfs_grid = [row[:] for row in grid]

        bfs_result = max_area_bfs(bfs_grid)
        dfs_result = max_area_dfs(dfs_grid)

        print(f"Test Case {i}:")
        print("BFS Result:", bfs_result)
        print("DFS Result:", dfs_result)
        print("Expected:", expected)
        print("Passed:", bfs_result == expected and dfs_result == expected)
        print("-" * 40)


if __name__ == "__main__":
    main()
