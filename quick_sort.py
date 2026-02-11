def quick_sort(arr):
    """
    Helper function to initiate the recursive quick sort process.
    """
    # Create a copy to perform in-place sorting without modifying original list
    # in an unexpected way if the user passes a list that is used elsewhere.
    # The actual sorting is done in-place within the _quick_sort_recursive function.
    arr_copy = arr[:] 
    _quick_sort_recursive(arr_copy, 0, len(arr_copy) - 1)
    return arr_copy

def _quick_sort_recursive(arr, low, high):
    """
    The main recursive function that sorts the sub-array.
    """
    if low < high:
        # pi is the partitioning index, arr[pi] is now at the right place
        pi = partition(arr, low, high)

        # Recursively sort elements before partition and after partition
        _quick_sort_recursive(arr, low, pi - 1)
        _quick_sort_recursive(arr, pi + 1, high)

def partition(arr, low, high):
    """
    This function takes the last element as the pivot, places the pivot
    element at its correct position in sorted array, and places all smaller
    elements to the left of the pivot and all greater elements to the right.
    (Lomuto Partition Scheme)
    """
    # Choose the rightmost element as pivot
    pivot = arr[high]

    # Pointer for the greater element
    i = low - 1

    # Traverse through all elements, compare each element with pivot
    for j in range(low, high):
        if arr[j] <= pivot:
            # If element smaller than pivot is found, increment i and swap
            # it with the current element at j
            i = i + 1
            arr[i], arr[j] = arr[j], arr[i]

    # Swap the pivot element with the greater element specified by i
    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    # Return the position from where partition is done
    return i + 1

