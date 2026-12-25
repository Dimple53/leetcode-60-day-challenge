#Leetcode #207. Course Schedule
#https://leetcode.com/problems/course-schedule/


from collections import deque


# Approach 1: DFS + Cycle Detection
def can_finish_dfs(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]

    for course, prerequisite in prerequisites:
        graph[prerequisite].append(course)

    # 0 = Unvisited, 1 = Visiting, 2 = Visited
    state = [0] * num_courses

    def dfs(course):
        if state[course] == 1:
            return False

        if state[course] == 2:
            return True

        state[course] = 1

        for neighbor in graph[course]:
            if not dfs(neighbor):
                return False

        state[course] = 2
        return True

    for course in range(num_courses):
        if state[course] == 0:
            if not dfs(course):
                return False

    return True


# Approach 2: BFS + Kahn's Algorithm
def can_finish_bfs(num_courses, prerequisites):
    graph = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses

    for course, prerequisite in prerequisites:
        graph[prerequisite].append(course)
        indegree[course] += 1

    queue = deque()

    for course in range(num_courses):
        if indegree[course] == 0:
            queue.append(course)

    completed = 0

    while queue:
        current = queue.popleft()
        completed += 1

        for neighbor in graph[current]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    return completed == num_courses


def main():
    test_cases = [
        (2, [[1, 0]], True),
        (2, [[1, 0], [0, 1]], False),
        (4, [[1, 0], [2, 1], [3, 2]], True),
        (3, [[1, 0], [2, 1], [0, 2]], False),
        (5, [], True),
        (3, [[1, 0], [2, 0]], True),
        (1, [[0, 0]], False),
        (4, [[1, 0], [2, 1], [3, 1]], True)
    ]

    for i, (num_courses, prerequisites, expected) in enumerate(
        test_cases, 1
    ):
        dfs_result = can_finish_dfs(
            num_courses, prerequisites
        )

        bfs_result = can_finish_bfs(
            num_courses, prerequisites
        )

        print(f"Test Case {i}:")
        print("DFS Result:", dfs_result)
        print("BFS Result:", bfs_result)
        print("Expected:", expected)
        print(
            "Passed:",
            dfs_result == expected and bfs_result == expected
        )
        print("-" * 45)


if __name__ == "__main__":
    main()
