# LeetCode #33: Search in Rotated Sorted Array
#https://leetcode.com/problems/search-in-rotated-sorted-array/



# Approach 1: Brute Force
# Time: O(n)
# Space: O(1)

def search_brute(nums, target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i

    return -1


# Approach 2: Modified Binary Search
# Time: O(log n)
# Space: O(1)

def search_optimized(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2

        if nums[mid] == target:
            return mid

        # Check if the left half is sorted
        if nums[left] <= nums[mid]:

            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1

        # Otherwise, the right half is sorted
        else:

            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1


def main():
    test_cases = [
        ([4, 5, 6, 7, 0, 1, 2], 0),
        ([4, 5, 6, 7, 0, 1, 2], 3),
        ([1], 0),
        ([3, 1], 1),
        ([5, 1, 3], 5),
        ([6, 7, 1, 2, 3, 4, 5], 4),
        ([7, 8, 1, 2, 3, 4, 5, 6], 6)
    ]

    for nums, target in test_cases:
        brute = search_brute(nums, target)
        optimized = search_optimized(nums, target)

        print("Array:", nums)
        print("Target:", target)
        print("Brute Force:", brute)
        print("Binary Search:", optimized)
        print("-" * 45)


if __name__ == "__main__":
    main()