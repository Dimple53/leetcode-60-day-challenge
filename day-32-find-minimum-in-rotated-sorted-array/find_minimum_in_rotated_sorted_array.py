# LeetCode #153: Find Minimum in Rotated Sorted Array
#https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/



# Approach 1: Brute Force
# Time: O(n)
# Space: O(1)

def find_min_brute(nums):
    minimum = nums[0]

    for num in nums:
        if num < minimum:
            minimum = num

    return minimum


# Approach 2: Binary Search
# Time: O(log n)
# Space: O(1)

def find_min_optimized(nums):
    left = 0
    right = len(nums) - 1

    while left < right:
        mid = left + (right - left) // 2

        if nums[mid] > nums[right]:
            left = mid + 1
        else:
            right = mid

    return nums[left]


def main():
    test_cases = [
        [3, 4, 5, 1, 2],
        [4, 5, 6, 7, 0, 1, 2],
        [11, 13, 15, 17],
        [2, 1],
        [5, 1, 2, 3, 4],
        [1]
    ]

    for nums in test_cases:
        brute = find_min_brute(nums)
        optimized = find_min_optimized(nums)

        print("Array:", nums)
        print("Brute Force:", brute)
        print("Binary Search:", optimized)
        print("-" * 40)


if __name__ == "__main__":
    main()