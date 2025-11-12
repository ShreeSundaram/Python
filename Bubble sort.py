def bubble_sort(arr):
    n = len(arr)
    for i in range(n):  # Outer loop
        for j in range(1, n - i):  # Inner loop
            if arr[j - 1] > arr[j]:  # If left > right, swap
                arr[j - 1], arr[j] = arr[j], arr[j - 1]  # Python swap
    return arr


# Example usage
numbers = [5, 1, 4, 2, 8]
print("Unsorted:", numbers)
print("Sorted:", bubble_sort(numbers))
