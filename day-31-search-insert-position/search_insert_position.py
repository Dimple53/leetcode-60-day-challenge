# LeetCode #35: Search Insert Position
#https://leetcode.com/problems/search-insert-position/



# Approach 1: Brute Force
# Time: O(n)
# Space: O(1)

def search_insert_brute(nums, target):
    for i in range(len(nums)):
        if nums[i] >= target:
            return i

    return len(nums)


# Approach 2: Binary Search
# Time: O(log n)
# Space: O(1)

def search_insert_optimized(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2

        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return left


def main():
    test_cases = [
        ([1, 3, 5, 6], 5),
        ([1, 3, 5, 6], 2),
        ([1, 3, 5, 6], 7),
        ([1, 3, 5, 6], 0),
        ([1], 0),
        ([1], 1),
    ]

    for nums, target in test_cases:
        brute = search_insert_brute(nums, target)
        optimized = search_insert_optimized(nums, target)

        print("Array:", nums)
        print("Target:", target)
        print("Brute Force:", brute)
        print("Binary Search:", optimized)
        print("-" * 35)


if __name__ == "__main__":
    main()