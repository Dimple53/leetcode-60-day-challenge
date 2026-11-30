#LeetCode #278 First Bad Version
#https://leetcode.com/problems/first-bad-version/

# Helper function to simulate LeetCode API
def is_bad_version(version, bad):
    return version >= bad


# Approach 1: Brute Force - Linear Search
def first_bad_version_brute(n, bad):
    for version in range(1, n + 1):
        if is_bad_version(version, bad):
            return version

    return -1


# Approach 2: Optimized - Binary Search
def first_bad_version(n, bad):
    left = 1
    right = n

    while left < right:
        mid = left + (right - left) // 2

        if is_bad_version(mid, bad):
            right = mid
        else:
            left = mid + 1

    return left


def main():
    test_cases = [
        (5, 4),
        (1, 1),
        (10, 1),
        (10, 10),
        (20, 15)
    ]

    for n, bad in test_cases:
        print("Total Versions:", n)
        print("Actual First Bad Version:", bad)
        print("Brute Force:", first_bad_version_brute(n, bad))
        print("Binary Search:", first_bad_version(n, bad))
        print()


if __name__ == "__main__":
    main()