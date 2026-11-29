#Leetcode 704. Binary Search
#https://leetcode.com/problems/binary-search/


# Approach 1: Brute Force - Linear Search
def binary_search_brute(nums, target):

    for i in range(len(nums)):
        if nums[i] == target:
            return i

    return -1


# Approach 2: Optimized - Binary Search
def binary_search(nums, target):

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

    return -1


def main():

    test_cases = [
        ([ -1, 0, 3, 5, 9, 12 ], 9),
        ([ -1, 0, 3, 5, 9, 12 ], 2),
        ([5], 5),
        ([2, 5], 5),
        ([1, 3, 5, 7, 9], 1),
        ([1, 3, 5, 7, 9], 9)
    ]

    for nums, target in test_cases:
        print("Array:", nums)
        print("Target:", target)
        print("Brute Force:", binary_search_brute(nums, target))
        print("Binary Search:", binary_search(nums, target))
        print()


if __name__ == "__main__":
    main()