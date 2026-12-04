# LeetCode #875 Koko Eating Bananas



# Approach 1: Brute Force
# Time: O(n * m), where m = max(piles)
# Space: O(1)

def min_eating_speed_brute(piles, h):
    for k in range(1, max(piles) + 1):
        hours = 0

        for pile in piles:
            hours += (pile + k - 1) // k

        if hours <= h:
            return k

    return max(piles)


# Approach 2: Binary Search on Answer
# Time: O(n * log(m)), where m = max(piles)
# Space: O(1)

def min_eating_speed_optimized(piles, h):
    left = 1
    right = max(piles)

    while left < right:
        mid = left + (right - left) // 2

        hours = 0

        for pile in piles:
            hours += (pile + mid - 1) // mid

        if hours <= h:
            right = mid
        else:
            left = mid + 1

    return left


def main():
    test_cases = [
        ([3, 6, 7, 11], 8),
        ([30, 11, 23, 4, 20], 5),
        ([30, 11, 23, 4, 20], 6),
        ([1, 1, 1, 1], 4),
        ([312884470], 312884469)
    ]

    for piles, h in test_cases:
        brute = min_eating_speed_brute(piles, h)
        optimized = min_eating_speed_optimized(piles, h)

        print("Piles:", piles)
        print("Hours:", h)
        print("Brute Force:", brute)
        print("Binary Search:", optimized)
        print("-" * 40)


if __name__ == "__main__":
    main()