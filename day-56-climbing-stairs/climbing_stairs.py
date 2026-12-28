
# LeetCode #70 - Climbing Stairs
#https://leetcode.com/problems/climbing-stairs/



# Approach 1: Brute Force (Recursion)
# Time: O(2^n)
# Space: O(n)

def climb_stairs_brute(n):
    if n <= 2:
        return n

    return climb_stairs_brute(n - 1) + climb_stairs_brute(n - 2)


# Approach 2: Memoization (Top-Down DP)
# Time: O(n)
# Space: O(n)

def climb_stairs_memo(n):
    memo = {}

    def solve(steps):
        if steps <= 2:
            return steps

        if steps in memo:
            return memo[steps]

        memo[steps] = solve(steps - 1) + solve(steps - 2)
        return memo[steps]

    return solve(n)


# Approach 3: Optimized DP (Bottom-Up)
# Time: O(n)
# Space: O(1)

def climb_stairs_optimized(n):
    if n <= 2:
        return n

    prev2 = 1
    prev1 = 2

    for i in range(3, n + 1):
        current = prev1 + prev2
        prev2 = prev1
        prev1 = current

    return prev1


# Main Function
def main():
    test_cases = [
        (1, 1),
        (2, 2),
        (3, 3),
        (4, 5),
        (5, 8),
        (6, 13),
        (10, 89),
        (20, 10946)
    ]

    print("Climbing Stairs - Test Results\n")

    for n, expected in test_cases:
        brute = climb_stairs_brute(n)
        memo = climb_stairs_memo(n)
        optimized = climb_stairs_optimized(n)

        print(f"n = {n}")
        print(f"Brute Force: {brute}")
        print(f"Memoization: {memo}")
        print(f"Optimized DP: {optimized}")
        print(f"Expected: {expected}")
        print("PASS" if optimized == expected else "FAIL")
        print("-" * 30)


if __name__ == "__main__":
    main()
