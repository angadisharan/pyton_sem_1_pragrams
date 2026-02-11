def binary_search(arr, target):
    """
    Performs a binary search on a sorted array.
    
    Args:
        arr (list): A sorted list of elements.
        target: The value to search for.
        
    Returns:
        int: The index of the target if found, otherwise -1.
    """
    low = 0
    high = len(arr) - 1

    while low <= high:
        # Calculate the middle index
        # Use (low + high) // 2 for integer division
        mid = (low + high) // 2
        
        # Check if the target is found at the middle
        if arr[mid] == target:
            return mid
            
        # If the target is greater, ignore the left half
        elif arr[mid] < target:
            low = mid + 1
            
        # If the target is smaller, ignore the right half
        else:
            high = mid - 1
            
    # If the loop finishes without finding the target
    return -1

# Example usage:
sorted_list = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
target_value = 11

result = binary_search(sorted_list, target_value)

if result != -1:
    print(f"Element {target_value} found at index {result}")
else:
    print(f"Element {target_value} not found in the list")

