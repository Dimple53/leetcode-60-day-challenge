# Leetcode #215. Kth Largest Element in an Array
# https://leetcode.com/problems/kth-largest-element-in-an-array/
import heapq


# Approach 1: Brute Force - Sorting
def find_kth_largest_sorting(nums, k):
    nums.sort(reverse=True)
    return nums[k - 1]


# Approach 2: Optimized - Min Heap
def find_kth_largest_heap(nums, k):
    min_heap = []

    for num in nums:
        heapq.heappush(min_heap, num)

        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return min_heap[0]


def main():
    test_cases = [
        ([3, 2, 1, 5, 6, 4], 2, 5),
        ([3, 2, 3, 1, 2, 4, 5, 5, 6], 4, 4),
        ([1], 1, 1),
        ([7, 6, 5, 4, 3, 2, 1], 3, 5),
        ([-1, -2, -3, -4, -5], 2, -2),
        ([5, 5, 5, 5], 2, 5),
        ([10, 20, 30, 40, 50], 1, 50)
    ]

    for i, (nums, k, expected) in enumerate(test_cases, 1):

        sorting_result = find_kth_largest_sorting(
            nums.copy(), k
        )

        heap_result = find_kth_largest_heap(
            nums.copy(), k
        )

        print(f"Test Case {i}:")
        print("Sorting Result:", sorting_result)
        print("Heap Result:", heap_result)
        print("Expected:", expected)

        passed = (
            sorting_result == expected
            and heap_result == expected
        )

        print("Passed:", passed)
        print("-" * 40)


if __name__ == "__main__":
    main()
