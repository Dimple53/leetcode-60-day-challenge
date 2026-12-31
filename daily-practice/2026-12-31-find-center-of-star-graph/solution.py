
# Find Center of Star Graph
# LeetCode #1791


# Approach 1: Brute Force - Count Degrees
# Time: O(n)
# Space: O(n)

def find_center_brute(edges):
    degree = {}

    for u, v in edges:
        degree[u] = degree.get(u, 0) + 1
        degree[v] = degree.get(v, 0) + 1

    for node, count in degree.items():
        if count == len(edges):
            return node


# Approach 2: Optimized - First Two Edges
# Time: O(1)
# Space: O(1)

def find_center_optimized(edges):
    if edges[0][0] in edges[1]:
        return edges[0][0]

    return edges[0][1]


# Main Function
def main():
    test_cases = [
        ([[1, 2], [2, 3], [4, 2]], 2),
        ([[1, 2], [5, 1], [1, 3], [1, 4]], 1),
        ([[3, 2], [2, 1]], 2),
        ([[10, 20], [30, 20], [40, 20], [50, 20]], 20)
    ]

    print("Find Center of Star Graph - Test Results\n")

    for edges, expected in test_cases:
        brute = find_center_brute(edges)
        optimized = find_center_optimized(edges)

        print(f"Edges: {edges}")
        print(f"Brute Force: {brute}")
        print(f"Optimized: {optimized}")
        print(f"Expected: {expected}")
        print("PASS" if optimized == expected else "FAIL")
        print("-" * 40)


if __name__ == "__main__":
    main()
