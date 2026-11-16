"""
=====================================================
UNIT 5 DISCUSSION: SEARCH ALGORITHMS (LINEAR vs BINARY)
=====================================================

INSTRUCTIONS:
In this assignment, you will implement and analyze two
fundamental search algorithms: linear search and binary search.

You will demonstrate your understanding by modifying the
provided code, running experiments on different dataset sizes,
and clearly explaining your results through code comments
and program output.
"""


def linear_search(lst, target):
    """
    Linear search checks each element from beginning to end.
    Its worst-case time complexity is O(n) because it may
    need to check every item in the list.
    """
    for i in range(len(lst)):
        if lst[i] == target:
            return i
        return -1
    
def binary_search(lst, target):
    """
    Binary search works on a sorted list.
    Its time complexity is O(log n) because each
    iteration reduces the search space by half.
    """
    left = 0
    right = len(lst) - 1

    while left <= right:
        middle = (left + right) // 2

        if lst[middle] == target:
            return middle
        elif lst[middle] < target:
            #search the right half.
            left = middle + 1
        else:
            #search the left half.
            right = middle - 1

        return -1

def test_searches(values, target):
    linear_result = linear_search(values, target)
    binary_result = binary_search(values, target)

    print(f"Searching for {target}:")
    print(f"Linear search index: {linear_result}")
    print(f"Binary search index: {binary_result}")

    if linear_result == -1:
        print("Result: Value not found.")
    else:
        print(f"Result: Found at index {linear_result}.")
        

def main():
    print("=== UNIT 5: SEARCH ALGORITHMS ===")

    # Small dataset
    print("\n=== UNIT 5: SMALL DATASET TEST ===")

    small_list = [10, 20, 30, 40, 50, 60]

    print("Small dataset:", small_list)

    # search for value that exists.

    test_searches(small_list, 40)
    
    # Search for Value that does not exist
    test_searches(small_list, 35)

    #Both algorithms return the correct results
    # Linear search checks items one at a time
    # Binary search repeadtedly divides the search space.

    #Large DATASET
    print("\n=== LARGE DATASET TEST ===")

    large_list = list(range(1, 10001))

    print("Dataset size:", len(large_list))

    test_searches(large_list, 10000)

    # Linear search must check all 10,000 items
    # to find the last values in this dataset.
    # Binary search checks at most 14 positions.
    # This shows why binary search is more efficient
    # when working with large sorted datasets.

    print("Linear search: Up to 10,000 checks")
    print("Binary search: At most 14 checks")

    # EDGE CASES
    print("\n=== EDGE CASE TESTS ===")

    #Edge case 1: Empty list.
    # Both searches return -1 because no elements exist.
    print("\nEmpty list:")
    test_searches([], 5)

    #Edge case 2: Single-element list.
    # Both searches return index 0.
    print("\nSingle-element list:")
    test_searches([7], 7)

    # Edge case 3: Target at the first position.
    print("\nFirst position:")
    test_searches([2, 4, 6, 8], 2)

    # Edge case 4: Target at the last position.
    print("\nLast position:")
    test_searches([2, 4, 6, 8], 8)

    # CONCLUSION
    print("\n=== CONCLUSION ===")

    print("Linear search works on sorted or unsorted lists.")
    print("Binary search requires a sorted list.")
    print("Binary search is more efficient for large datasets.")


    if __name__ == "__main__":
        main()
        
    


   
