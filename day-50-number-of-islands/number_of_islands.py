#Leetcode #200. Number of Islands
#https://leetcode.com/problems/number-of-islands/


from collections import deque


# Approach 1: BFS
def num_islands_bfs(grid):
    if not grid:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    islands = 0

    for r in range(rows):
        for c in range(cols):

            if grid[r][c] == '1':
                islands += 1

                queue = deque([(r, c)])
                grid[r][c] = '0'

                while queue:
                    row, col = queue.popleft()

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
                            grid[nr][nc] == '1'):

                            grid[nr][nc] = '0'
                            queue.append((nr, nc))

    return islands


# Approach 2: DFS (Optimized)
def num_islands_dfs(grid):
    if not grid:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    islands = 0

    def dfs(r, c):
        if (r < 0 or r >= rows or
            c < 0 or c >= cols or
            grid[r][c] == '0'):
            return

        grid[r][c] = '0'

        dfs(r - 1, c)
        dfs(r + 1, c)
        dfs(r, c - 1)
        dfs(r, c + 1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == '1':
                islands += 1
                dfs(r, c)

    return islands


def main():
    test_cases = [
        (
            [
                ['1', '1', '1', '1', '0'],
                ['1', '1', '0', '1', '0'],
                ['1', '1', '0', '0', '0'],
                ['0', '0', '0', '0', '0']
            ],
            1
        ),
        (
            [
                ['1', '1', '0', '0', '0'],
                ['1', '1', '0', '0', '0'],
                ['0', '0', '1', '0', '0'],
                ['0', '0', '0', '1', '1']
            ],
            3
        ),
        (
            [['1', '0', '1'], ['0', '1', '0'], ['1', '0', '1']],
            5
        ),
        (
            [['0', '0'], ['0', '0']],
            0
        ),
        (
            [['1']],
            1
        ),
        (
            [],
            0
        )
    ]

    for i, (grid, expected) in enumerate(test_cases, 1):
        bfs_grid = [row[:] for row in grid]
        dfs_grid = [row[:] for row in grid]

        bfs_result = num_islands_bfs(bfs_grid)
        dfs_result = num_islands_dfs(dfs_grid)

        print(f"Test Case {i}:")
        print("BFS:", bfs_result)
        print("DFS:", dfs_result)
        print("Expected:", expected)
        print("Passed:", bfs_result == expected and dfs_result == expected)
        print("-" * 40)


if __name__ == "__main__":
    main()
