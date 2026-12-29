
# LeetCode #198 - House Robber



# Approach 1: Brute Force (Recursion)
# Time: O(2^n)
# Space: O(n)

def rob_brute(nums):
    def solve(index):
        if index >= len(nums):
            return 0

        rob_current = nums[index] + solve(index + 2)
        skip_current = solve(index + 1)

        return max(rob_current, skip_current)

    return solve(0)


# Approach 2: Memoization (Top-Down DP)
# Time: O(n)
# Space: O(n)

def rob_memo(nums):
    memo = {}

    def solve(index):
        if index >= len(nums):
            return 0

        if index in memo:
            return memo[index]

        rob_current = nums[index] + solve(index + 2)
        skip_current = solve(index + 1)

        memo[index] = max(rob_current, skip_current)
        return memo[index]

    return solve(0)


# Approach 3: Tabulation (Bottom-Up DP)
# Time: O(n)
# Space: O(n)

def rob_tabulation(nums):
    n = len(nums)

    if n == 0:
        return 0

    if n == 1:
        return nums[0]

    dp = [0] * n
    dp[0] = nums[0]
    dp[1] = max(nums[0], nums[1])

    for i in range(2, n):
        dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])

    return dp[n - 1]


# Approach 4: Space Optimized DP
# Time: O(n)
# Space: O(1)

def rob_optimized(nums):
    prev2 = 0
    prev1 = 0

    for money in nums:
        current = max(prev1, prev2 + money)
        prev2 = prev1
        prev1 = current

    return prev1


# Main Function
def main():
    test_cases = [
        ([1, 2, 3, 1], 4),
        ([2, 7, 9, 3, 1], 12),
        ([2, 1, 1, 2], 4),
        ([5], 5),
        ([10, 5], 10),
        ([2, 7, 9, 3, 1, 5], 16),
        ([0, 0, 0], 0),
        ([], 0)
    ]

    print("House Robber - Test Results\n")

    for nums, expected in test_cases:
        brute = rob_brute(nums)
        memo = rob_memo(nums)
        tabulation = rob_tabulation(nums)
        optimized = rob_optimized(nums)

        print(f"Input: {nums}")
        print(f"Brute Force: {brute}")
        print(f"Memoization: {memo}")
        print(f"Tabulation: {tabulation}")
        print(f"Optimized DP: {optimized}")
        print(f"Expected: {expected}")
        print("PASS" if optimized == expected else "FAIL")
        print("-" * 40)


if __name__ == "__main__":
    main()
