

def selection_sort(arr):
    n = len(arr)
    # Outer loop to traverse through all array elements
    for i in range(n):
        # Find the minimum element in the remaining unsorted array
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
                
        # Swap the found minimum element with the first element of the unsorted part
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr

# Example Usage:
my_list = [64, 25, 12, 22, 11]
print(f"Original list: {my_list}")

sorted_list = selection_sort(my_list)
print(f"Sorted list: {sorted_list}")


