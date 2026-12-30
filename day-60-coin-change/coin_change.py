# LeetCode #322 : Coin Change
#https://leetcode.com/problems/coin-change/



# Approach 1: Brute Force (Recursion)
# Time: Exponential
# Space: O(amount / min(coins)) - recursion stack

def coin_change_brute(coins, amount):
    if amount == 0:
        return 0

    min_coins = float('inf')

    for coin in coins:
        if amount >= coin:
            result = coin_change_brute(coins, amount - coin)

            if result != -1:
                min_coins = min(min_coins, result + 1)

    return min_coins if min_coins != float('inf') else -1


# Approach 2: Memoization (Top-Down DP)
# Time: O(amount * n)
# Space: O(amount)

def coin_change_memo(coins, amount):
    memo = {}

    def solve(remaining):
        if remaining == 0:
            return 0

        if remaining < 0:
            return float('inf')

        if remaining in memo:
            return memo[remaining]

        min_coins = float('inf')

        for coin in coins:
            result = solve(remaining - coin)
            min_coins = min(min_coins, result + 1)

        memo[remaining] = min_coins
        return min_coins

    result = solve(amount)
    return result if result != float('inf') else -1


# Approach 3: Tabulation (Bottom-Up DP)
# Time: O(amount * n)
# Space: O(amount)

def coin_change_tabulation(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for current_amount in range(1, amount + 1):
        for coin in coins:
            if current_amount >= coin:
                dp[current_amount] = min(
                    dp[current_amount],
                    dp[current_amount - coin] + 1
                )

    return dp[amount] if dp[amount] != float('inf') else -1


# Approach 4: Optimized Bottom-Up DP
# Time: O(amount * n)
# Space: O(amount)

def coin_change_optimized(coins, amount):
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0

    for current_amount in range(1, amount + 1):
        for coin in coins:
            if coin <= current_amount:
                dp[current_amount] = min(
                    dp[current_amount],
                    dp[current_amount - coin] + 1
                )

    return dp[amount] if dp[amount] <= amount else -1


# Main Function
def main():
    test_cases = [
        ([1, 2, 5], 11, 3),
        ([2], 3, -1),
        ([1], 0, 0),
        ([1], 5, 5),
        ([2, 5, 10, 1], 27, 4),
        ([186, 419, 83, 408], 6249, 20)
    ]

    print("Coin Change - Test Results\n")

    for coins, amount, expected in test_cases:
        brute = coin_change_brute(coins, amount)
        memo = coin_change_memo(coins, amount)
        tabulation = coin_change_tabulation(coins, amount)
        optimized = coin_change_optimized(coins, amount)

        print(f"Coins: {coins}, Amount: {amount}")
        print(f"Brute Force: {brute}")
        print(f"Memoization: {memo}")
        print(f"Tabulation: {tabulation}")
        print(f"Optimized DP: {optimized}")
        print(f"Expected: {expected}")
        print("PASS" if optimized == expected else "FAIL")
        print("-" * 40)


if __name__ == "__main__":
    main()
